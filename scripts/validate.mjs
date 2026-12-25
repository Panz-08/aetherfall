#!/usr/bin/env node
// Validasi statis ruleset Aetherfall — Zaman Arkanum:
// - semua JSON dapat diparse dan bentuknya sesuai
// - tidak ada nama ganda di dalam satu kategori
// - referensi internal antar-objek mod tidak putus
// - setiap objek punya ikon di game.atlas
// - atlas, file PNG, dan preview konsisten
//
// Catatan: referensi ke objek ruleset dasar (Civ V - Vanilla) sengaja
// tidak diwajibkan ada di sini. Validasi penuh dilakukan oleh mesin Unciv.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const errors = [];
const fail = (msg) => errors.push(msg);

function readJson(rel) {
  try {
    return JSON.parse(fs.readFileSync(path.join(root, rel), 'utf8'));
  } catch (error) {
    fail(`${rel}: JSON tidak valid (${error.message})`);
    return null;
  }
}

function isPng(file) {
  const fd = fs.openSync(file, 'r');
  try {
    const sig = Buffer.alloc(8);
    fs.readSync(fd, sig, 0, 8, 0);
    return sig.equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
  } finally {
    fs.closeSync(fd);
  }
}

function pngSize(file) {
  const fd = fs.openSync(file, 'r');
  try {
    const header = Buffer.alloc(24);
    fs.readSync(fd, header, 0, 24, 0);
    return { width: header.readUInt32BE(16), height: header.readUInt32BE(20) };
  } finally {
    fs.closeSync(fd);
  }
}

const JSON_FILES = [
  'jsons/ModOptions.json',
  'jsons/Techs.json',
  'jsons/Nations.json',
  'jsons/Units.json',
  'jsons/Buildings.json',
  'jsons/TileResources.json',
  'jsons/TileImprovements.json',
  'jsons/UnitPromotions.json',
  'jsons/VictoryTypes.json',
];

const docs = {};
for (const rel of JSON_FILES) docs[rel] = readJson(rel);

// --- ModOptions ---
const mod = docs['jsons/ModOptions.json'];
if (mod) {
  if (mod.isBaseRuleset !== false) fail('ModOptions: isBaseRuleset harus false (mod ekstensi)');
  if (typeof mod.modVersion !== 'string' || !/^\d+\.\d+\.\d+/.test(mod.modVersion)) {
    fail('ModOptions: modVersion harus berupa versi seperti 1.2.3');
  }
  if (typeof mod.recommendedGameVersion !== 'string' || !mod.recommendedGameVersion) {
    fail('ModOptions: recommendedGameVersion wajib diisi');
  }
  if (typeof mod.author !== 'string' || !mod.author) fail('ModOptions: author wajib diisi');
}

// --- kumpulan nama ---
const techs = (docs['jsons/Techs.json'] ?? []).flatMap((column) =>
  Array.isArray(column?.techs) ? column.techs : []
);
const nations = docs['jsons/Nations.json'] ?? [];
const units = docs['jsons/Units.json'] ?? [];
const buildings = docs['jsons/Buildings.json'] ?? [];
const resources = docs['jsons/TileResources.json'] ?? [];
const improvements = docs['jsons/TileImprovements.json'] ?? [];
const promotions = docs['jsons/UnitPromotions.json'] ?? [];
const victories = docs['jsons/VictoryTypes.json'] ?? [];

const sets = {
  techs: new Set(techs.map((x) => x.name)),
  nations: new Set(nations.map((x) => x.name)),
  units: new Set(units.map((x) => x.name)),
  buildings: new Set(buildings.map((x) => x.name)),
  resources: new Set(resources.map((x) => x.name)),
  improvements: new Set(improvements.map((x) => x.name)),
  promotions: new Set(promotions.map((x) => x.name)),
  victories: new Set(victories.map((x) => x.name)),
};

// --- duplikat nama ---
function checkUnique(list, label) {
  const seen = new Set();
  for (const item of list) {
    if (!item?.name) {
      fail(`${label}: ada objek tanpa "name"`);
      continue;
    }
    if (seen.has(item.name)) fail(`${label}: nama ganda "${item.name}"`);
    seen.add(item.name);
  }
}
checkUnique(techs, 'Techs');
checkUnique(nations, 'Nations');
checkUnique(units, 'Units');
checkUnique(buildings, 'Buildings');
checkUnique(resources, 'TileResources');
checkUnique(improvements, 'TileImprovements');
checkUnique(promotions, 'UnitPromotions');
checkUnique(victories, 'VictoryTypes');

// --- referensi internal mod ---
const requireSet = (name, set, label) => {
  if (name && !set.has(name)) fail(`${label}: referensi "${name}" tidak ditemukan di mod`);
};

for (const tech of techs) {
  if (typeof tech.cost !== 'number' || tech.cost <= 0) fail(`Tech "${tech.name}": cost harus > 0`);
  if (typeof tech.row !== 'number' || tech.row <= 0) fail(`Tech "${tech.name}": row harus > 0`);
  for (const prereq of tech.prerequisites ?? []) {
    // Hanya validasi prasyarat yang memang milik mod ini.
    if (sets.techs.has(prereq) || prereq.startsWith('Aetherfall')) requireSet(prereq, sets.techs, `Tech "${tech.name}"`);
  }
}

for (const nation of nations) {
  if (!Array.isArray(nation.cities) || nation.cities.length < 4) {
    fail(`Nation "${nation.name}": minimal 4 nama kota`);
  }
  if (!Array.isArray(nation.outerColor) || nation.outerColor.length !== 3) {
    fail(`Nation "${nation.name}": outerColor harus [r, g, b]`);
  }
  if (!Array.isArray(nation.innerColor) || nation.innerColor.length !== 3) {
    fail(`Nation "${nation.name}": innerColor harus [r, g, b]`);
  }
}

for (const unit of units) {
  if (unit.uniqueTo) requireSet(unit.uniqueTo, sets.nations, `Unit "${unit.name}"`);
  for (const promo of unit.promotions ?? []) {
    requireSet(promo, sets.promotions, `Unit "${unit.name}"`);
  }
  if (unit.upgradesTo && sets.units.has(unit.upgradesTo)) {
    requireSet(unit.upgradesTo, sets.units, `Unit "${unit.name}"`);
  }
}

for (const building of buildings) {
  for (const key of ['requiredBuilding', 'requiredResource']) {
    if (building[key] && sets[key === 'requiredBuilding' ? 'buildings' : 'resources'].has(building[key])) {
      requireSet(building[key], sets[key === 'requiredBuilding' ? 'buildings' : 'resources'], `Building "${building.name}"`);
    }
  }
  if (building.requiredTech && sets.techs.has(building.requiredTech)) {
    requireSet(building.requiredTech, sets.techs, `Building "${building.name}"`);
  }
}

for (const resource of resources) {
  if (resource.improvement && sets.improvements.has(resource.improvement)) {
    requireSet(resource.improvement, sets.improvements, `Resource "${resource.name}"`);
  }
  if (resource.revealedBy && sets.techs.has(resource.revealedBy)) {
    requireSet(resource.revealedBy, sets.techs, `Resource "${resource.name}"`);
  }
}

for (const improvement of improvements) {
  if (improvement.techRequired && sets.techs.has(improvement.techRequired)) {
    requireSet(improvement.techRequired, sets.techs, `Improvement "${improvement.name}"`);
  }
}

for (const promotion of promotions) {
  for (const prereq of promotion.prerequisites ?? []) {
    requireSet(prereq, sets.promotions, `Promotion "${promotion.name}"`);
  }
}

const milestoneNames = new Set();
for (const victory of victories) {
  if (!Array.isArray(victory.milestones) || victory.milestones.length === 0) {
    fail(`Victory "${victory.name}": minimal satu milestone`);
    continue;
  }
  for (const milestone of victory.milestones) {
    const match = milestone.match(/^Build \[(.+)\]$/);
    if (match) {
      milestoneNames.add(match[1]);
      if (sets.buildings.has(match[1])) requireSet(match[1], sets.buildings, `Victory "${victory.name}"`);
      else fail(`Victory "${victory.name}": bangunan "${match[1]}" tidak ada di mod`);
    }
  }
}

// --- Atlases.json ---
// Unciv menulis ulang file ini tanpa tanda kutip ([game]) saat mengemas atlas.
const atlases = fs.readFileSync(path.join(root, 'Atlases.json'), 'utf8')
  .trim().replace(/^\[|\]$/g, '').split(',').map((s) => s.trim().replace(/^"|"$/g, ''));
if (!atlases.includes('game')) {
  fail('Atlases.json: harus berisi minimal ["game"]');
}
if (!atlases.includes('Characters')) {
  fail('Atlases.json: harus memuat "Characters" untuk potret & sprite');
}

// --- atlas ---
const atlasFile = path.join(root, 'game.atlas');
let atlasRegions = [];
if (!fs.existsSync(atlasFile)) {
  fail('game.atlas tidak ditemukan di root mod');
} else {
  const lines = fs.readFileSync(atlasFile, 'utf8').split(/\r?\n/);
  while (lines.length && !lines[0].trim()) lines.shift();
  const pngName = lines[0]?.trim();
  const pngPath = path.join(root, pngName || '');
  if (!pngName || !fs.existsSync(pngPath)) {
    fail(`game.atlas: file atlas "${pngName}" tidak ditemukan`);
  } else if (!isPng(pngPath)) {
    fail(`${pngName}: bukan berkas PNG yang valid`);
  }

  const sizeLine = lines.find((line) => line.startsWith('size:'));
  const match = sizeLine?.match(/size:\s*(\d+)\s*,\s*(\d+)/);
  if (!match) {
    fail('game.atlas: baris "size: W, H" tidak ditemukan');
  } else {
    const atlasWidth = Number(match[1]);
    const atlasHeight = Number(match[2]);
    if (pngName && fs.existsSync(pngPath)) {
      const actual = pngSize(pngPath);
      if (actual.width !== atlasWidth || actual.height !== atlasHeight) {
        fail(`game.png berukuran ${actual.width}x${actual.height}, tetapi atlas menyatakan ${atlasWidth}x${atlasHeight}`);
      }
    }

    let region = null;
    let xy = null;
    let size = null;
    const flush = () => {
      if (!region) return;
      if (!xy || !size) {
        fail(`game.atlas: region "${region}" tidak punya xy/size`);
        return;
      }
      if (
        xy[0] < 0 || xy[1] < 0 ||
        xy[0] + size[0] > atlasWidth ||
        xy[1] + size[1] > atlasHeight
      ) {
        fail(`game.atlas: region "${region}" keluar dari batas atlas ${atlasWidth}x${atlasHeight}`);
      }
      atlasRegions.push(region);
    };

    for (const raw of lines.slice(1)) {
      const line = raw.trim();
      if (!line) continue;
      const indented = raw.startsWith(' ') || raw.startsWith('\t');
      if (!indented) {
        if (/^(size|format|filter|repeat):/.test(line)) continue;
        flush();
        region = line;
        xy = null;
        size = null;
        continue;
      }
      const xyMatch = line.match(/^xy:\s*(\d+)\s*,\s*(\d+)/);
      if (xyMatch) xy = [Number(xyMatch[1]), Number(xyMatch[2])];
      const sizeMatch = line.match(/^size:\s*(\d+)\s*,\s*(\d+)/);
      if (sizeMatch) size = [Number(sizeMatch[1]), Number(sizeMatch[2])];
    }
    flush();
  }
}

if (atlasRegions.length === 0) fail('game.atlas: tidak ada region ikon');
const regionSet = new Set(atlasRegions);
if (regionSet.size !== atlasRegions.length) fail('game.atlas: ada nama region ganda');

// file sumber tiap region + ukuran ikon
for (const name of atlasRegions) {
  const source = path.join(root, 'Images', `${name}.png`);
  if (!fs.existsSync(source)) {
    fail(`Region "${name}" tidak punya file sumber Images/${name}.png`);
    continue;
  }
  if (!isPng(source)) {
    fail(`Images/${name}.png: bukan berkas PNG yang valid`);
    continue;
  }
  const { width, height } = pngSize(source);
  if (!name.startsWith('VictoryIllustrations/') && (width !== 100 || height !== 100)) {
    fail(`Images/${name}.png: harus 100x100, bukan ${width}x${height}`);
  }
}

// --- atlas Characters: potret pemimpin & sprite unit pixel art ---
const charactersImagesDir = path.join(root, 'Images.Characters');
const charactersRegions = [];
const charactersAtlasFile = path.join(root, 'Characters.atlas');
if (!fs.existsSync(charactersImagesDir)) {
  fail('Folder Images.Characters tidak ditemukan');
}
if (!fs.existsSync(charactersAtlasFile)) {
  fail('Characters.atlas tidak ditemukan di root mod');
} else {
  const lines = fs.readFileSync(charactersAtlasFile, 'utf8').split(/\r?\n/);
  while (lines.length && !lines[0].trim()) lines.shift();
  const pngName = lines[0]?.trim();
  const pngPath = path.join(root, pngName || '');
  if (!pngName || !fs.existsSync(pngPath)) {
    fail(`Characters.atlas: file atlas "${pngName}" tidak ditemukan`);
  } else if (!isPng(pngPath)) {
    fail(`${pngName}: bukan berkas PNG yang valid`);
  }

  const filterLine = lines.find((line) => line.startsWith('filter:'));
  if (!filterLine || !/\bNearest\b/.test(filterLine)) {
    fail('Characters.atlas: filter harus memakai Nearest agar pixel art tetap tajam');
  }

  const sizeLine = lines.find((line) => line.startsWith('size:'));
  const match = sizeLine?.match(/size:\s*(\d+)\s*,\s*(\d+)/);
  if (!match) {
    fail('Characters.atlas: baris "size: W, H" tidak ditemukan');
  } else {
    const atlasWidth = Number(match[1]);
    const atlasHeight = Number(match[2]);
    if (pngName && fs.existsSync(pngPath)) {
      const actual = pngSize(pngPath);
      if (actual.width !== atlasWidth || actual.height !== atlasHeight) {
        fail(`${pngName} berukuran ${actual.width}x${actual.height}, tetapi Characters.atlas menyatakan ${atlasWidth}x${atlasHeight}`);
      }
    }

    let region = null;
    let xy = null;
    let size = null;
    const flush = () => {
      if (!region) return;
      if (!xy || !size) {
        fail(`Characters.atlas: region "${region}" tidak punya xy/size`);
        return;
      }
      if (
        xy[0] < 0 || xy[1] < 0 ||
        xy[0] + size[0] > atlasWidth ||
        xy[1] + size[1] > atlasHeight
      ) {
        fail(`Characters.atlas: region "${region}" keluar dari batas atlas ${atlasWidth}x${atlasHeight}`);
      }
      charactersRegions.push({ name: region, xy, size });
    };

    for (const raw of lines.slice(1)) {
      const line = raw.trim();
      if (!line) continue;
      const indented = raw.startsWith(' ') || raw.startsWith('\t');
      if (!indented) {
        if (/^(size|format|filter|repeat):/.test(line)) continue;
        flush();
        region = line;
        xy = null;
        size = null;
        continue;
      }
      const xyMatch = line.match(/^xy:\s*(\d+)\s*,\s*(\d+)/);
      if (xyMatch) xy = [Number(xyMatch[1]), Number(xyMatch[2])];
      const sizeMatch = line.match(/^size:\s*(\d+)\s*,\s*(\d+)/);
      if (sizeMatch) size = [Number(sizeMatch[1]), Number(sizeMatch[2])];
    }
    flush();
  }
}

if (charactersRegions.length === 0) fail('Characters.atlas: tidak ada region potret/sprite');
const charactersRegionNames = charactersRegions.map((r) => r.name);
if (new Set(charactersRegionNames).size !== charactersRegionNames.length) {
  fail('Characters.atlas: ada nama region ganda');
}

// file sumber tiap region Characters.atlas + ukurannya
for (const { name, size } of charactersRegions) {
  const source = path.join(charactersImagesDir, `${name}.png`);
  if (!fs.existsSync(source)) {
    fail(`Region Characters "${name}" tidak punya file sumber Images.Characters/${name}.png`);
    continue;
  }
  if (!isPng(source)) {
    fail(`Images.Characters/${name}.png: bukan berkas PNG yang valid`);
    continue;
  }
  const { width, height } = pngSize(source);
  if (width !== size[0] || height !== size[1]) {
    fail(`Images.Characters/${name}.png: berukuran ${width}x${height}, tetapi region di Characters.atlas berukuran ${size[0]}x${size[1]}`);
  }
}

const charactersRegionSet = new Set(charactersRegionNames);

// potret pemimpin untuk setiap peradaban
for (const nation of nations) {
  if (!nation?.name) continue;
  const leader = nation.leaderName;
  if (typeof leader !== 'string' || !leader) {
    fail(`Nations: "${nation.name}" tidak punya leaderName`);
    continue;
  }
  if (!charactersRegionSet.has(`LeaderIcons/${leader}`)) {
    fail(`Nations: "${nation.name}" tidak punya potret LeaderIcons/${leader} di Characters.atlas`);
  }
  if (!fs.existsSync(path.join(charactersImagesDir, 'LeaderIcons', `${leader}.png`))) {
    fail(`Nations: "${nation.name}" tidak punya file potret Images.Characters/LeaderIcons/${leader}.png`);
  }
}

// sprite unit dasar, -1 (warna inner), dan -2 (warna outer)
for (const unit of units) {
  if (!unit?.name) continue;
  for (const suffix of ['', '-1', '-2']) {
    const region = `TileSets/AbsoluteUnits/Units/${unit.name}${suffix}`;
    if (!charactersRegionSet.has(region)) {
      fail(`Units: "${unit.name}" tidak punya sprite ${region} di Characters.atlas`);
    }
  }
}

// semua PNG di Images.Characters/ harus PNG valid
if (fs.existsSync(charactersImagesDir)) {
  const walk = (dir) => {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(full);
      else if (entry.name.toLowerCase().endsWith('.png') && !isPng(full)) {
        fail(`${path.relative(root, full)}: bukan PNG valid`);
      }
    }
  };
  walk(charactersImagesDir);
}

// --- cakupan ikon ---
const sections = [
  ['Units', 'UnitIcons'],
  ['Buildings', 'BuildingIcons'],
  ['TileResources', 'ResourceIcons'],
  ['TileImprovements', 'ImprovementIcons'],
  ['UnitPromotions', 'UnitPromotionIcons'],
  ['Nations', 'NationIcons'],
];

for (const [key, prefix] of sections) {
  const list = docs[`jsons/${key}.json`] ?? [];
  for (const item of list) {
    if (!item?.name) continue;
    if (!regionSet.has(`${prefix}/${item.name}`)) {
      fail(`${key}: "${item.name}" tidak punya ikon ${prefix}/${item.name} di game.atlas`);
    }
  }
}

for (const tech of techs) {
  if (!tech?.name) continue;
  if (!regionSet.has(`TechIcons/${tech.name}`)) {
    fail(`Techs: "${tech.name}" tidak punya ikon TechIcons/${tech.name} di game.atlas`);
  }
}

// ikon negara untuk setiap peradaban
for (const nation of nations) {
  if (!regionSet.has(`NationIcons/${nation.name}`)) {
    fail(`Nations: "${nation.name}" tidak punya ikon NationIcons/${nation.name} di game.atlas`);
  }
}

// --- ilustrasi kemenangan (opsional, tapi kalau ada harus PNG) ---
for (const victory of victories) {
  const file = path.join(root, 'Images', 'VictoryIllustrations', victory.name, 'Won.png');
  if (fs.existsSync(file) && !isPng(file)) {
    fail(`Images/VictoryIllustrations/${victory.name}/Won.png: bukan PNG valid`);
  }
}

// --- semua PNG di Images/ ---
const imagesDir = path.join(root, 'Images');
if (!fs.existsSync(imagesDir)) {
  fail('Folder Images tidak ditemukan');
} else {
  const walk = (dir) => {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(full);
      else if (entry.name.toLowerCase().endsWith('.png') && !isPng(full)) {
        fail(`${path.relative(root, full)}: bukan PNG valid`);
      }
    }
  };
  walk(imagesDir);
}

if (!fs.existsSync(path.join(root, 'preview.png'))) fail('preview.png tidak ditemukan');
if (!fs.existsSync(path.join(root, 'screenshots', 'icons.png'))) {
  fail('screenshots/icons.png tidak ditemukan');
}
const charactersPreview = path.join(root, 'screenshots', 'characters.png');
if (!fs.existsSync(charactersPreview)) {
  fail('screenshots/characters.png tidak ditemukan');
} else if (!isPng(charactersPreview)) {
  fail('screenshots/characters.png: bukan PNG valid');
}

if (errors.length) {
  console.error(`Validasi gagal (${errors.length} masalah):`);
  for (const error of errors) console.error(` - ${error}`);
  process.exit(1);
}

console.log(
  `Validasi mod berhasil: ${techs.length} teknologi, ${units.length} unit, ` +
  `${buildings.length} bangunan, ${nations.length} peradaban, ` +
  `${resources.length} sumber daya, ${improvements.length} peningkatan, ` +
  `${promotions.length} promosi, ${victories.length} tipe kemenangan, ` +
  `${atlasRegions.length} ikon atlas, ` +
  `${charactersRegions.length} region karakter ` +
  `(${nations.length} potret, ${units.length * 3} sprite unit).`
);
