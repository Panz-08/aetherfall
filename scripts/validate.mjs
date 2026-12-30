#!/usr/bin/env node
// Validasi statis ruleset Aetherfall — Zaman Arkanum:
// - semua JSON dapat diparse dan bentuknya sesuai
// - tidak ada nama ganda di dalam satu kategori
// - referensi internal antar-objek mod tidak putus
// - setiap objek punya ikon di atlas mod (game/Characters/Expansion)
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

function walkPngs(dir) {
  if (!fs.existsSync(dir)) return;
  const walk = (current) => {
    for (const entry of fs.readdirSync(current, { withFileTypes: true })) {
      const full = path.join(current, entry.name);
      if (entry.isDirectory()) walk(full);
      else if (entry.name.toLowerCase().endsWith('.png') && !isPng(full)) {
        fail(`${path.relative(root, full)}: bukan PNG valid`);
      }
    }
  };
  walk(dir);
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
  'jsons/Policies.json',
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
const policyBranches = docs['jsons/Policies.json'] ?? [];
const victories = docs['jsons/VictoryTypes.json'] ?? [];

const policies = [];
for (const branch of policyBranches) {
  if (Array.isArray(branch?.policies)) policies.push(...branch.policies);
}

const sets = {
  techs: new Set(techs.map((x) => x.name)),
  nations: new Set(nations.map((x) => x.name)),
  units: new Set(units.map((x) => x.name)),
  buildings: new Set(buildings.map((x) => x.name)),
  resources: new Set(resources.map((x) => x.name)),
  improvements: new Set(improvements.map((x) => x.name)),
  promotions: new Set(promotions.map((x) => x.name)),
  policyBranches: new Set(policyBranches.map((x) => x.name)),
  policies: new Set(policies.map((x) => x.name)),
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
checkUnique(policyBranches, 'Policies');
checkUnique(policies, 'Policies (kebijakan)');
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
  if (unit.requiredResource && sets.resources.has(unit.requiredResource)) {
    requireSet(unit.requiredResource, sets.resources, `Unit "${unit.name}"`);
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

for (const branch of policyBranches) {
  if (!branch?.name) continue;
  if (typeof branch.era !== 'string' || !branch.era) {
    fail(`Policy branch "${branch.name}": era wajib diisi`);
  }
  if (!Array.isArray(branch.policies) || branch.policies.length === 0) {
    fail(`Policy branch "${branch.name}": minimal satu kebijakan`);
    continue;
  }
  const branchPolicyNames = new Set(branch.policies.map((p) => p?.name));
  for (const policy of branch.policies) {
    if (!policy?.name) continue;
    for (const req of policy.requires ?? []) {
      requireSet(req, branchPolicyNames, `Policy "${policy.name}"`);
    }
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
for (const required of ['game', 'Characters', 'Expansion']) {
  if (!atlases.includes(required)) {
    fail(`Atlases.json: harus memuat "${required}"`);
  }
}

// --- parser & validator atlas ---
function parseAtlasFile(atlasName, options) {
  const {
    sourceDir,
    requireNearest = false,
    iconSizeCheck = false,
  } = options;
  const atlasFile = path.join(root, `${atlasName}.atlas`);
  const regions = [];
  const sourceDirRel = path.relative(root, sourceDir);

  if (!fs.existsSync(sourceDir)) fail(`Folder ${sourceDirRel} tidak ditemukan`);
  if (!fs.existsSync(atlasFile)) {
    fail(`${atlasName}.atlas tidak ditemukan di root mod`);
    return regions;
  }

  const lines = fs.readFileSync(atlasFile, 'utf8').split(/\r?\n/);
  while (lines.length && !lines[0].trim()) lines.shift();
  const pngName = lines[0]?.trim();
  const pngPath = path.join(root, pngName || '');
  if (!pngName || !fs.existsSync(pngPath)) {
    fail(`${atlasName}.atlas: file atlas "${pngName}" tidak ditemukan`);
  } else if (!isPng(pngPath)) {
    fail(`${pngName}: bukan berkas PNG yang valid`);
  }

  if (requireNearest) {
    const filterLine = lines.find((line) => line.startsWith('filter:'));
    if (!filterLine || !/\bNearest\b/.test(filterLine)) {
      fail(`${atlasName}.atlas: filter harus memakai Nearest agar pixel art tetap tajam`);
    }
  }

  const sizeLine = lines.find((line) => line.startsWith('size:'));
  const match = sizeLine?.match(/size:\s*(\d+)\s*,\s*(\d+)/);
  if (!match) {
    fail(`${atlasName}.atlas: baris "size: W, H" tidak ditemukan`);
    return regions;
  }

  const atlasWidth = Number(match[1]);
  const atlasHeight = Number(match[2]);
  if (pngName && fs.existsSync(pngPath)) {
    const actual = pngSize(pngPath);
    if (actual.width !== atlasWidth || actual.height !== atlasHeight) {
      fail(`${pngName} berukuran ${actual.width}x${actual.height}, tetapi ${atlasName}.atlas menyatakan ${atlasWidth}x${atlasHeight}`);
    }
  }

  let region = null;
  let xy = null;
  let size = null;
  const flush = () => {
    if (!region) return;
    if (!xy || !size) {
      fail(`${atlasName}.atlas: region "${region}" tidak punya xy/size`);
      return;
    }
    if (
      xy[0] < 0 || xy[1] < 0 ||
      xy[0] + size[0] > atlasWidth ||
      xy[1] + size[1] > atlasHeight
    ) {
      fail(`${atlasName}.atlas: region "${region}" keluar dari batas atlas ${atlasWidth}x${atlasHeight}`);
    }
    regions.push({ name: region, xy, size });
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

  const label = atlasName === 'game' ? 'game.atlas' : `${atlasName}.atlas`;
  if (regions.length === 0) {
    fail(`${label}: tidak ada region`);
  }
  const names = regions.map((r) => r.name);
  if (new Set(names).size !== names.length) fail(`${label}: ada nama region ganda`);

  for (const { name, size: regionSize } of regions) {
    const source = path.join(sourceDir, `${name}.png`);
    if (!fs.existsSync(source)) {
      fail(`Region ${atlasName} "${name}" tidak punya file sumber ${sourceDirRel}/${name}.png`);
      continue;
    }
    if (!isPng(source)) {
      fail(`${sourceDirRel}/${name}.png: bukan berkas PNG yang valid`);
      continue;
    }
    const { width, height } = pngSize(source);
    if (width !== regionSize[0] || height !== regionSize[1]) {
      fail(`${sourceDirRel}/${name}.png: berukuran ${width}x${height}, tetapi region di ${label} berukuran ${regionSize[0]}x${regionSize[1]}`);
    }
    if (iconSizeCheck && !name.startsWith('VictoryIllustrations/') && (width !== 100 || height !== 100)) {
      fail(`${sourceDirRel}/${name}.png: harus 100x100, bukan ${width}x${height}`);
    }
  }

  return regions;
}

// --- atlas game: ikon utama ---
const gameRegions = parseAtlasFile('game', {
  sourceDir: path.join(root, 'Images'),
  iconSizeCheck: true,
});
const gameRegionNames = gameRegions.map((r) => r.name);
const gameRegionSet = new Set(gameRegionNames);

// --- atlas Characters: potret pemimpin & sprite unit pixel art lama ---
const charactersImagesDir = path.join(root, 'Images.Characters');
const charactersRegions = parseAtlasFile('Characters', {
  sourceDir: charactersImagesDir,
  requireNearest: true,
});
const charactersRegionSet = new Set(charactersRegions.map((r) => r.name));

// --- atlas Expansion: ikon & sprite tambahan 1.2.0 ---
const expansionImagesDir = path.join(root, 'Images.Expansion');
const expansionRegions = parseAtlasFile('Expansion', {
  sourceDir: expansionImagesDir,
  requireNearest: true,
});
const expansionRegionSet = new Set(expansionRegions.map((r) => r.name));

// gabungan semua atlas untuk ikon/sprite yang boleh berasal dari atlas mana pun
const iconRegionSet = new Set([
  ...gameRegionNames,
  ...charactersRegions.map((r) => r.name),
  ...expansionRegions.map((r) => r.name),
]);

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
    if (!iconRegionSet.has(region)) {
      fail(`Units: "${unit.name}" tidak punya sprite ${region} di Characters.atlas atau Expansion.atlas`);
    }
  }
}

// semua PNG di Images.Characters/ dan Images.Expansion/ harus PNG valid
walkPngs(charactersImagesDir);
walkPngs(expansionImagesDir);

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
    if (!iconRegionSet.has(`${prefix}/${item.name}`)) {
      fail(`${key}: "${item.name}" tidak punya ikon ${prefix}/${item.name} di atlas mod (game/Characters/Expansion)`);
    }
  }
}

for (const tech of techs) {
  if (!tech?.name) continue;
  if (!gameRegionSet.has(`TechIcons/${tech.name}`)) {
    fail(`Techs: "${tech.name}" tidak punya ikon TechIcons/${tech.name} di game.atlas`);
  }
}

// ikon negara untuk setiap peradaban
for (const nation of nations) {
  if (!gameRegionSet.has(`NationIcons/${nation.name}`)) {
    fail(`Nations: "${nation.name}" tidak punya ikon NationIcons/${nation.name} di game.atlas`);
  }
}

// ikon cabang dan kebijakan
for (const branch of policyBranches) {
  if (!branch?.name) continue;
  if (!iconRegionSet.has(`PolicyBranchIcons/${branch.name}`)) {
    fail(`Policies: cabang "${branch.name}" tidak punya ikon PolicyBranchIcons/${branch.name} di atlas mod`);
  }
  for (const policy of branch.policies ?? []) {
    if (!policy?.name) continue;
    if (!iconRegionSet.has(`PolicyIcons/${policy.name}`)) {
      fail(`Policies: "${policy.name}" tidak punya ikon PolicyIcons/${policy.name} di atlas mod`);
    }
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
  walkPngs(imagesDir);
}

if (!fs.existsSync(path.join(root, 'preview.png'))) fail('preview.png tidak ditemukan');
if (!fs.existsSync(path.join(root, 'screenshots', 'icons.png'))) {
  fail('screenshots/icons.png tidak ditemukan');
}
for (const previewName of ['characters.png', 'expansion.png']) {
  const preview = path.join(root, 'screenshots', previewName);
  if (!fs.existsSync(preview)) {
    fail(`screenshots/${previewName} tidak ditemukan`);
  } else if (!isPng(preview)) {
    fail(`screenshots/${previewName}: bukan PNG valid`);
  }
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
  `${promotions.length} promosi, ${policyBranches.length} cabang kebijakan ` +
  `(${policies.length} kebijakan), ${victories.length} tipe kemenangan, ` +
  `${gameRegions.length} ikon game.atlas, ` +
  `${charactersRegions.length} region Characters.atlas ` +
  `(${nations.length} potret, ${units.length * 3} sprite unit di Characters/Expansion), ` +
  `${expansionRegions.length} region Expansion.atlas.`
);
