# Aetherfall — Zaman Arkanum

[![CI](https://github.com/Panz-08/aetherfall/actions/workflows/ci.yml/badge.svg)](https://github.com/Panz-08/aetherfall/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

![Aetherfall — Zaman Arkanum](preview.png)

Mod fantasy untuk **Unciv**: sihir, naga, elf, kurcaci, orc, iblis, dan lima peradaban yang berebut masa depan dunia. Dibuat oleh **panz-08** sebagai **extension mod** — aman digabung dengan ruleset dasar dan tidak menimpa isi game.

> Semua nama, cerita, dan karakter di mod ini original. Inspirasi diambil dari tradisi fantasy secara umum, bukan dari judul anime tertentu. Tidak ada karakter, nama, atau alur cerita dari karya lain yang disalin.

| Info | Keterangan |
|---|---|
| Versi | **1.1.0** |
| Dibuat untuk | Unciv **4.22.14-patch1** |
| Tipe | Extension mod (`isBaseRuleset: false`) |
| Penulis | **panz-08** |
| Bahasa | Indonesia |

---

## Galeri ikon

Semua ikon dibuat khusus untuk mod ini: siluet satu warna berlatar transparan, lalu dikemas ke dalam atlas Unciv. Lingkaran dan warna ditambahkan oleh game.

![Ikon Aetherfall](screenshots/icons.png)

---

## Potret & sprite

Potret pemimpin dan sprite unit memakai **pixel art** yang dikemas ke dalam `Characters.atlas` dan `Characters.png` dengan filter `Nearest` agar tetap tajam. Setiap peradaban punya potret pemimpin 256×256, dan ke-14 unit mod punya tiga variasi sprite: dasar, `-1` (warna *inner* peradaban), serta `-2` (warna *outer* peradaban).

![Potret & sprite Aetherfall](screenshots/characters.png)

Sprite unit tampil otomatis pada set unit **AbsoluteUnits** (bawaan Unciv). File sumber potret ada di `Images.Characters/LeaderIcons/`, sedangkan sprite unit ada di `Images.Characters/TileSets/AbsoluteUnits/Units/`.

---

## Isi mod

| Kategori | Jumlah | Ringkasan |
|---|---:|---|
| Peradaban | 5 | Sylvaneth, Khazadrun, Vashkar, Infernal, Arkanum |
| Teknologi | 8 | Dua jalur sihir, rune, roh, pedang, naga, dan iblis |
| Unit | 14 | 9 unit umum + 5 unit khas peradaban |
| Bangunan | 8 | 6 bangunan + 1 national wonder + 1 keajaiban |
| Sumber daya | 4 | 2 strategic, 1 bonus, 1 luxury |
| Peningkatan tile | 4 | Tambang Mana, Tambang Mithril, Leyline, Hutan Suci |
| Promosi | 9 | Sihir, pedang, pertahanan, naga, dan iblis |
| Potret pemimpin | 5 | Pixel art 256×256 untuk tiap pemimpin peradaban |
| Sprite unit | 14 | 3 variasi per unit: dasar, `-1` warna inner, `-2` warna outer |
| Tipe kemenangan | 1 | **Kebangkitan Arkanum** |

---

## Lima peradaban

### Konsorsium Sylvaneth
**Aelithra Vaelor** — penjaga hutan tua yang tidak pernah menulis sejarah di batu.
- Bias mulai: **Forest**
- Unit pemanah bergerak lebih cepat dan bertarung lebih baik di hutan.
- Unit khas: **Pemanah Sylvaneth** (menggantikan Archer).

### Benteng Khazadrun
**Thorgrim Runebrand** — penempa yang percaya bahwa janji harus punya berat.
- Bias mulai: **Hill**
- Produksi bangunan lebih cepat dan pertahanan kota sangat kuat.
- Unit khas: **Penjaga Khazad** (menggantikan Spearman).

### Gerombolan Vashkar
**Urgash Skullmaw** — pemimpin perapian yang mengukur nama dari apa yang dibawa pulang.
- Bias mulai: **Plains**
- Serangan darat lebih kuat dan produksi unit melee lebih cepat.
- Unit khas: **Prajurit Gerombolan** (menggantikan Swordsman).

### Dominion Infernal
**Malzareth Vex** — pemegang kontrak pertama, kolektor janji yang belum dibayar.
- Bias mulai: **Desert**
- Unit memulihkan HP setelah membunuh musuh dan menyerang lebih kuat.
- Unit khas: **Legiuner Infernal** (menggantikan Longswordsman).

### Principality Arkanum
**Seraphine Aldraste** — Archmage yang memerintah dengan data, bukan darah.
- Bias mulai: **Grassland**
- Sudah menguasai **Studi Arkanum** sejak awal dan mendapat bonus science saat empire bahagia.
- Unit khas: **Arkanis Kerajaan** (menggantikan Penyihir Tempur).

---

## Pohon teknologi baru

Teknologi mod ditempatkan di kolom yang sudah ada, sehingga pohon riset tetap menyatu dengan Civ V.

| Teknologi | Era | Prasyarat | Membuka |
|---|---|---|---|
| **Studi Arkanum** | Classical | Writing | Kristal Mana, Perpustakaan Arkanum, Penyihir Magang |
| **Tempa Rune** | Classical | Bronze Working | Mithril, Tambang Rune, Penempa Rune, Tambang Mithril |
| **Perjanjian Roh** | Medieval | Philosophy, Studi Arkanum | Kuil Roh, Hutan Suci, Ranger Hutan |
| **Ilmu Pedang** | Medieval | Horseback Riding, Iron Working | Dojo, Pendekar Pedang |
| **Jalinan Elemen** | Medieval | Mathematics, Studi Arkanum | Menara Penyihir, Leyline, Penyihir Tempur, promosi Jalinan Elemen |
| **Lore Naga** | Renaissance | Compass, Jalinan Elemen | Sarang Naga, Naga Muda |
| **Sihir Tinggi** | Renaissance | Acoustics, Lore Naga | Penyihir Agung, Naga Purba, Menara Agung |
| **Panggilan Iblis** | Renaissance | Banking, Perjanjian Roh | Gerbang Neraka, Ksatria Iblis |

---

## Unit

| Unit | Tipe | Kekuatan | Jarak | Biaya | Teknologi | Catatan |
|---|---|---:|---:|---:|---|---|
| Penyihir Magang | Archery | 5 / 8 | 2 | 60 | Studi Arkanum | Bisa menyembuhkan di luar wilayah |
| Penyihir Tempur | Archery | 12 / 18 | 2 | 140 | Jalinan Elemen | Butuh Kristal Mana |
| Penyihir Agung | Archery | 20 / 32 | 3 | 300 | Sihir Tinggi | Bisa bergerak setelah menyerang |
| Pendekar Pedang | Sword | 24 | — | 160 | Ilmu Pedang | Memulihkan 20 HP setelah membunuh |
| Ranger Hutan | Archery | 12 / 17 | 2 | 130 | Perjanjian Roh | Penglihatan +1 |
| Penempa Rune | Sword | 16 | — | 120 | Tempa Rune | Memberi bonus kekuatan dan penyembuhan ke unit sekitar |
| Ksatria Iblis | Mounted | 30 | — | 240 | Panggilan Iblis | Butuh Mithril, memulihkan HP setelah membunuh |
| Naga Muda | Mounted | 38 | — | 400 | Lore Naga | Maksimal 2, tidak bisa dibeli |
| Naga Purba | Mounted | 55 | — | 600 | Sihir Tinggi | Maksimal 1, tidak bisa dibeli |
| Pemanah Sylvaneth | Archery | 6 / 10 | 2 | 45 | Archery | Khusus Sylvaneth |
| Penjaga Khazad | Sword | 16 | — | 65 | Bronze Working | Khusus Khazadrun, anti-mounted |
| Prajurit Gerombolan | Sword | 19 | — | 80 | Iron Working | Khusus Vashkar, dapat Culture dari kill |
| Legiuner Infernal | Sword | 28 | — | 160 | Steel | Khusus Infernal, kuat vs kota |
| Arkanis Kerajaan | Archery | 16 / 24 | 2 | 150 | Jalinan Elemen | Khusus Arkanum, butuh Kristal Mana |

---

## Bangunan dan keajaiban

| Bangunan | Biaya | Teknologi | Efek utama |
|---|---:|---|---|
| Perpustakaan Arkanum | 100 | Studi Arkanum | Science, slot Scientist, bonus dari Kristal Mana |
| Menara Penyihir | 200 | Jalinan Elemen | Science +25%, unit Archery mulai dengan XP |
| Kuil Roh | 120 | Perjanjian Roh | Faith, happiness |
| Dojo | 140 | Ilmu Pedang | Culture, produksi dan XP unit Melee |
| Tambang Rune | 170 | Tempa Rune | Produksi, butuh Mithril, bonus unit Melee |
| Sarang Naga | 280 | Lore Naga | XP unit Mounted, maksimal 3 per peradaban |
| Gerbang Neraka | 320 | Panggilan Iblis | National wonder, XP unit Melee, Great General gratis |
| **Menara Agung** | 600 | Sihir Tinggi | Keajaiban kemenangan: science, culture, faith, Great Scientist |

---

## Sumber daya dan peningkatan tile

| Sumber daya | Tipe | Terlihat dari | Peningkatan | Efek |
|---|---|---|---|---|
| Kristal Mana | Strategic | Studi Arkanum | Tambang Mana | +1 Production, +1 Science |
| Mithril | Strategic | Tempa Rune | Tambang Mithril | +2 Production |
| Kayu Purba | Bonus | Sejak awal | Lumber mill | +1 Production |
| Bunga Bulan | Luxury | Sejak awal | Plantation | +2 Gold |

Peningkatan tile baru:

- **Tambang Mana** — hanya untuk resource, tidak perlu menebang hutan.
- **Tambang Mithril** — produksi tinggi, dibuka Tempa Rune.
- **Leyline** — science dan faith, mendapat bonus setelah Sihir Tinggi.
- **Hutan Suci** — faith, culture, dan bonus bertahan 25% di hutan.

---

## Promosi

| Promosi | Untuk | Efek |
|---|---|---|
| Fokus Arkanum | Archery | +20% kekuatan vs kota |
| Jalinan Elemen | Archery | +1 range, +15% saat menyerang (perlu teknologi Jalinan Elemen) |
| Tebasan Baja | Sword | +25% saat menyerang |
| Langkah Bayangan | Sword, Scout | +1 movement |
| Penjaga Hutan | Archery | Gerak ganda di hutan, +25% di hutan |
| Kulit Naga | Sword, Mounted | +25% bertahan, +15 HP saat menyembuhkan |
| Darah Iblis | Sword, Mounted | Memulihkan 25 HP setelah membunuh |
| Rune Pelindung | Sword | Unit sekitar menyembuhkan +5 HP |
| Sayap Wyrm | Mounted | +1 movement, bisa melihat melewati penghalang |

---

## Kemenangan: Kebangkitan Arkanum

Bangun keajaiban **Menara Agung** untuk menang. Tidak perlu menaklukkan semua ibukota, tidak perlu meluncurkan pesawat luar angkasa — cukup satukan semua jalur sihir dalam satu menara.

Kemenangan ini berdampingan dengan tipe kemenangan bawaan. Kalau kamu ingin permainan fokus ke sihir, matikan tipe kemenangan lain saat membuat game.

---

## Cara pasang

### Opsi 1 — Download ZIP (paling gampang)

1. Klik **Code** → **Download ZIP** di halaman repo.
2. Ekstrak ZIP-nya.
3. Ganti nama folder hasil ekstrak (`aetherfall-main`) menjadi **`Aetherfall`**.
4. Pindahkan folder itu ke folder `mods` Unciv.

Lokasi folder `mods` biasanya:

- **Windows:** `%USERPROFILE%\Documents\My Games\Unciv\mods`
- **Linux:** `~/.local/share/Unciv/mods` atau folder `mods` di sebelah `Unciv.jar`
- **Android:** `Android/data/com.unciv.app/files/mods`

Struktur folder harus seperti ini:

```
mods/
└── Aetherfall/
    ├── jsons/
    ├── Images/
    ├── Images.Characters/   <- potret pemimpin & sprite unit
    ├── Atlases.json         <- ["game","Characters"]
    ├── game.atlas           <- wajib di root mod
    ├── game.png             <- wajib di root mod
    ├── Characters.atlas     <- wajib di root mod
    ├── Characters.png       <- wajib di root mod
    ├── preview.png
    ├── screenshots/
    └── README.md
```

> `game.atlas`/`game.png` dan `Characters.atlas`/`Characters.png` **wajib ada di root folder mod**, sejajar dengan `jsons` dan `Images`. Kalau file-file ini masuk ke dalam `Images/`, ikon serta potret/sprite mod tidak akan muncul. Pastikan `Atlases.json` memuat `game` dan `Characters`.

> Nama folder menentukan nama mod di daftar Unciv. Karena itu folder ini sebaiknya diberi nama **`Aetherfall`**, bukan `aetherfall-main`.

> Kalau hasil ekstrak menghasilkan folder bertingkat, pindahkan folder `Aetherfall` langsung ke `mods`.

### Opsi 2 — Clone lewat Git

```bash
cd path/ke/mods
git clone https://github.com/Panz-08/aetherfall.git Aetherfall
```

Untuk update:

```bash
cd Aetherfall
git pull
```

### Opsi 3 — Dari dalam Unciv

Buka **Mods** → **Download mod**, lalu cari `Aetherfall`. Kalau belum muncul di daftar resmi, gunakan dua opsi di atas.

### Mengaktifkan mod

1. Buka menu **Mods** di Unciv.
2. Aktifkan **Aetherfall**.
3. Pastikan ruleset dasar **Civ V - Vanilla** juga aktif.
4. Mulai game baru dan pilih peradaban Aetherfall.

---

## Kompatibilitas

- Mod ini **extension**, bukan base ruleset. Ia menambahkan teknologi, unit, bangunan, sumber daya, dan promosi ke ruleset dasar.
- Aman digabung dengan mod lain yang juga extension, selama tidak ada nama objek yang sama persis.
- Tidak mengubah aturan dasar, tidak menimpa unit/bangunan bawaan, dan tidak membutuhkan file game tambahan.
- Teknologi baru ditempatkan di kolom yang sudah ada agar pohon riset tetap rapi.

Kalau terjadi konflik nama dengan mod lain, ubah nama objek di salah satu mod atau aktifkan salah satunya saja.

---

## Validasi

Semua aset gambar sudah jadi dan ikut di repo, jadi tidak perlu generate ulang untuk memainkan mod.

### Prasyarat

- Node.js 20+

### Menjalankan validator

```bash
node scripts/validate.mjs
```

Validator memeriksa:

- semua JSON valid dan bentuknya sesuai
- tidak ada nama ganda dalam satu kategori
- referensi internal mod tidak putus
- setiap objek punya ikon di `game.atlas`
- `Atlases.json` memuat `game` dan `Characters`
- koordinat atlas, ukuran PNG, dan file sumber konsisten
- setiap region `Characters.atlas` punya PNG sumber di `Images.Characters/`, berada dalam batas atlas, dan ukurannya cocok
- setiap `leaderName` punya potret `LeaderIcons/<leaderName>`
- setiap unit punya sprite dasar, `-1`, dan `-2` di `TileSets/AbsoluteUnits/Units/`
- `Characters.atlas` memakai filter `Nearest` agar pixel art tetap tajam

Validasi penuh ruleset juga sudah dijalankan dengan mesin Unciv 4.22.14-patch1 dan menghasilkan **severity OK**.

---

## Struktur proyek

```
Aetherfall/
├── jsons/
│   ├── ModOptions.json
│   ├── Techs.json
│   ├── Nations.json
│   ├── Units.json
│   ├── Buildings.json
│   ├── TileResources.json
│   ├── TileImprovements.json
│   ├── UnitPromotions.json
│   └── VictoryTypes.json
├── Images/
│   ├── TechIcons/
│   ├── UnitIcons/
│   ├── BuildingIcons/
│   ├── ResourceIcons/
│   ├── ImprovementIcons/
│   ├── UnitPromotionIcons/
│   ├── NationIcons/
│   └── VictoryIllustrations/
├── Images.Characters/       <- sumber PNG atlas Characters
│   ├── LeaderIcons/         <- 5 potret pemimpin (256×256)
│   └── TileSets/
│       └── AbsoluteUnits/
│           └── Units/       <- 14 unit × 3 variasi sprite
├── scripts/
│   └── validate.mjs
├── screenshots/
│   ├── characters.png       <- pratinjau potret & sprite
│   └── icons.png
├── .github/workflows/ci.yml
├── Atlases.json
├── game.atlas
├── game.png
├── Characters.atlas
├── Characters.png
├── preview.png
├── LICENSE
└── README.md
```

---

## Kredit

- **Ruleset & desain:** panz-08
- **Ikon UI:** siluet asli buatan khusus untuk mod ini
- **Potret & sprite unit:** pixel art asli buatan khusus untuk mod ini
- **Font preview:** DejaVu Serif / DejaVu Sans
- **Mesin:** [Unciv](https://github.com/yairm210/Unciv) oleh yairm210 dan kontributor

---

## Lisensi

[MIT](LICENSE) © 2026 panz-08

Silakan pakai, ubah, dan bagikan ulang. Kalau kamu membuat versi turunan, sebutkan sumbernya.
