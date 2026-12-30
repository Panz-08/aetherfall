# Aetherfall — Zaman Arkanum

[![CI](https://github.com/Panz-08/aetherfall/actions/workflows/ci.yml/badge.svg)](https://github.com/Panz-08/aetherfall/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

![Aetherfall — Zaman Arkanum](preview.png)

Mod fantasy untuk **Unciv**: sihir, naga, elf, kurcaci, orc, iblis, dan lima peradaban yang berebut masa depan dunia. Dibuat oleh **panz-08** sebagai **extension mod** — aman digabung dengan ruleset dasar dan tidak menimpa isi game.

> Semua nama, cerita, dan karakter di mod ini original. Inspirasi diambil dari tradisi fantasy secara umum, bukan dari judul anime tertentu. Tidak ada karakter, nama, atau alur cerita dari karya lain yang disalin.

| Info | Keterangan |
|---|---|
| Versi | **1.2.0** — *Penjaga Elemen* |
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

Potret pemimpin dan sprite unit memakai **pixel art** yang dikemas ke dalam dua atlas terpisah dengan filter `Nearest` agar tetap tajam: `Characters.atlas`/`Characters.png` untuk potret pemimpin dan 14 unit lama, serta `Expansion.atlas`/`Expansion.png` untuk 14 unit baru beserta ikon-ikon 1.2.0. Setiap peradaban punya potret pemimpin 256×256, dan ke-28 unit mod punya tiga variasi sprite: dasar, `-1` (warna *inner* peradaban), serta `-2` (warna *outer* peradaban).

![Potret & sprite Aetherfall](screenshots/characters.png)

Sprite unit tampil otomatis pada set unit **AbsoluteUnits** (bawaan Unciv). File sumber potret dan sprite unit lama ada di `Images.Characters/`, sedangkan sprite unit baru ada di `Images.Expansion/TileSets/AbsoluteUnits/Units/`.

---

## Ekspansi 1.2.0 — Penjaga Elemen

Versi 1.2.0 menambahkan paket **Penjaga Elemen** tanpa mengubah objek atau aset lama: 14 unit baru, 8 promosi, 12 bangunan/keajaiban, 3 sumber daya, 3 peningkatan tile, dan cabang kebijakan **Jalan Arkanum** dengan 6 kebijakan.

![Ekspansi Penjaga Elemen](screenshots/expansion.png)

Semua ikon dan sprite baru berada di `Expansion.atlas`/`Expansion.png` (sumber di `Images.Expansion/`), dan atlas ini terdaftar di `Atlases.json` bersama `game` dan `Characters`.

---

## Isi mod

| Kategori | Jumlah | Ringkasan |
|---|---:|---|
| Peradaban | 5 | Sylvaneth, Khazadrun, Vashkar, Infernal, Arkanum |
| Teknologi | 8 | Dua jalur sihir, rune, roh, pedang, naga, dan iblis |
| Unit | 28 | 14 unit lama + 14 unit Penjaga Elemen |
| Bangunan | 20 | 8 bangunan lama + 12 bangunan/keajaiban baru (9 keajaiban + 3 bangunan kota) |
| Sumber daya | 7 | 3 strategic, 2 bonus, 2 luxury |
| Peningkatan tile | 7 | 4 lama + Sumur Elemen, Menara Pengintai, Altar Leluhur |
| Promosi | 17 | 9 promosi lama + 8 promosi baru |
| Cabang kebijakan | 1 | **Jalan Arkanum** (6 kebijakan) |
| Potret pemimpin | 5 | Pixel art 256×256 untuk tiap pemimpin peradaban |
| Sprite unit | 28 | 3 variasi per unit: dasar, `-1` warna inner, `-2` warna outer |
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

### Unit baru 1.2.0 (Penjaga Elemen)

| Unit | Tipe | Kekuatan | Jarak | Biaya | Teknologi | Catatan |
|---|---|---:|---:|---:|---|---|
| Penyihir Api | Archery | 11 / 17 | 2 | 150 | Jalinan Elemen | Butuh Inti Elemen, promosi Sentuhan Api, penghancur pertahanan kota |
| Penyihir Air | Archery | 11 / 15 | 2 | 150 | Jalinan Elemen | Butuh Inti Elemen, promosi Arus Air, memulihkan barisan |
| Penyihir Angin | Archery | 10 / 15 | 2 | 150 | Jalinan Elemen | Gerak 3, butuh Inti Elemen, promosi Langkah Angin |
| Penyihir Tanah | Archery | 16 / 14 | 2 | 160 | Jalinan Elemen | Butuh Inti Elemen, promosi Kulit Batu |
| Golem Rune | Sword | 32 | — | 220 | Tempa Rune | Butuh Mithril, promosi Kulit Batu, maksimal 3 per peradaban |
| Treant Purba | Sword | 28 | — | 200 | Perjanjian Roh | Gerak ganda di hutan, +30% di hutan |
| Griffin Kerajaan | Mounted | 30 | — | 280 | Lore Naga | Butuh Kristal Mana, gerak 5, mengabaikan biaya medan, bisa bergerak setelah menyerang, +2 penglihatan |
| Serigala Bayangan | Mounted | 18 | — | 110 | Studi Arkanum | Gerak 4, promosi Taring Liar dan Mata Arwah |
| Burung Api | Mounted | 26 | — | 300 | Sihir Tinggi | Butuh Inti Elemen, gerak 5, promosi Nyala Abadi, mengabaikan biaya medan, maksimal 2 |
| Raksasa Es | Sword | 36 | — | 300 | Lore Naga | Butuh Inti Elemen, promosi Napas Beku, maksimal 2 |
| Kura-Kura Benteng | Sword | 22 | — | 180 | Tempa Rune | Promosi Kulit Batu |
| Laba-Laba Kristal | Mounted | 24 | — | 190 | Jalinan Elemen | Butuh Kristal Mana, gerak ganda di perbukitan |
| Pengawal Kristal | Sword | 26 | — | 170 | Ilmu Pedang | Butuh Kristal Mana, +30% vs unit Mounted |
| Penyihir Es | Archery | 13 / 18 | 2 | 170 | Sihir Tinggi | Butuh Inti Elemen, promosi Napas Beku |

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

### Bangunan dan keajaiban baru 1.2.0

| Bangunan | Biaya | Teknologi | Efek utama |
|---|---:|---|---|
| **Obelisk Elemen** | 400 | Jalinan Elemen | Keajaiban: +3 science, +2 culture, unit Archery mulai dengan 15 XP di semua kota |
| **Jantung Hutan** | 300 | Perjanjian Roh | Keajaiban: +3 faith, Treant Purba gratis, +1 faith dari tile Forest |
| **Tungku Abadi** | 250 | Tempa Rune | Keajaiban: +3 production, Golem Rune gratis, +15% production bangunan |
| **Akademi Bintang** | 500 | Sihir Tinggi | Keajaiban: +4 science, Great Person gratis, +25% Great Person |
| **Arena Darah** | 400 | Ilmu Pedang | Keajaiban: +2 culture, +2 happiness, unit Melee mulai dengan 15 XP |
| **Takhta Jurang** | 400 | Panggilan Iblis | Keajaiban: +4 culture, +15% production unit Mounted |
| **Menara Jam Bintang** | 450 | Sihir Tinggi | Keajaiban: +3 science, +15% production bangunan |
| **Taman Rembulan** | 300 | Perjanjian Roh | Keajaiban: +3 culture, +1 happiness di semua kota |
| **Gerbang Kristal** | 400 | Jalinan Elemen | Keajaiban: +4 gold, +2 gold dari tile Kristal Mana |
| Altar Elemen | 120 | Jalinan Elemen | +1 faith, +2 science, +1 science dari tile Inti Elemen di kota ini |
| Kandang Griffin | 160 | Lore Naga | +2 production, unit Mounted mulai dengan 15 XP di kota ini |
| Lumbung Rune | 100 | Tempa Rune | +3 food |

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

### Sumber daya dan peningkatan baru 1.2.0

| Sumber daya | Tipe | Terlihat dari | Peningkatan | Efek |
|---|---|---|---|---|
| Inti Elemen | Strategic | Studi Arkanum | Sumur Elemen | +1 Production, +1 Science |
| Sutra Roh | Luxury | Sejak awal | Plantation | +2 Gold, +1 Gold dan +1 Culture dari peningkatan |
| Rumput Naga | Bonus | Sejak awal | Plantation | +1 Food, +1 Food dari peningkatan |

Peningkatan tile baru:

- **Sumur Elemen** — dibuka Studi Arkanum, 6 giliran, +1 science dan +1 production, hanya untuk resource.
- **Menara Pengintai** — dibuka Perjanjian Roh, 5 giliran, +50% bonus bertahan di daratan.
- **Altar Leluhur** — dibuka Perjanjian Roh, 6 giliran, +2 faith dan +1 culture di daratan.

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

### Promosi baru 1.2.0

| Promosi | Untuk | Efek |
|---|---|---|
| Nyala Abadi | Bawaan unit | +15 HP saat menyembuhkan |
| Napas Beku | Bawaan unit | +20% kekuatan saat bertahan |
| Sentuhan Api | Bawaan unit | +25% kekuatan vs kota |
| Arus Air | Bawaan unit | Unit sekitar memulihkan +10 HP saat menyembuhkan |
| Langkah Angin | Bawaan unit | Bisa bergerak setelah menyerang |
| Kulit Batu | Bawaan unit | +25% kekuatan saat bertahan |
| Taring Liar | Bawaan unit | +20% kekuatan saat menyerang |
| Mata Arwah | Bawaan unit | +1 penglihatan |

---

## Kebijakan: Jalan Arkanum

Cabang kebijakan **Jalan Arkanum** (era Medieval) memberi +2 Science di ibukota dan berfokus pada penyihir serta pertahanan sihir. Ikon cabang dan keenam kebijakannya berada di `Expansion.atlas`.

| Kebijakan | Posisi | Efek |
|---|---|---|
| Ajaran Elemen | Baris 1, kolom 2 | Unit Archery mulai dengan 15 XP di semua kota |
| Perjanjian Penjaga | Baris 1, kolom 4 | +20% production unit Mounted di semua kota |
| Arsip Bintang | Baris 2, kolom 1 | +2 Science dari setiap Perpustakaan Arkanum (perlu Ajaran Elemen) |
| Benteng Mantra | Baris 2, kolom 3 | +20% production keajaiban di semua kota (perlu Ajaran Elemen) |
| Konvergensi | Baris 2, kolom 5 | +25% Great Person generation di semua kota (perlu Perjanjian Penjaga) |
| Jalan Arkanum Complete | Penutup cabang | Great Person gratis, +1 Happiness di semua kota |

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
    ├── Images.Characters/   <- sumber potret pemimpin & sprite unit lama
    ├── Images.Expansion/    <- sumber ikon & sprite unit baru 1.2.0
    ├── Atlases.json         <- ["game","Characters","Expansion"]
    ├── game.atlas           <- wajib di root mod
    ├── game.png             <- wajib di root mod
    ├── Characters.atlas     <- wajib di root mod
    ├── Characters.png       <- wajib di root mod
    ├── Expansion.atlas      <- wajib di root mod
    ├── Expansion.png        <- wajib di root mod
    ├── preview.png
    ├── screenshots/
    └── README.md
```

> `game.atlas`/`game.png`, `Characters.atlas`/`Characters.png`, dan `Expansion.atlas`/`Expansion.png` **wajib ada di root folder mod**, sejajar dengan `jsons` dan folder `Images*`. Kalau file-file ini masuk ke dalam folder `Images/`, ikon serta potret/sprite mod tidak akan muncul. Pastikan `Atlases.json` memuat ketiga atlas: `game`, `Characters`, dan `Expansion`.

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

- Mod ini **extension**, bukan base ruleset. Ia menambahkan teknologi, unit, bangunan, sumber daya, peningkatan tile, promosi, dan cabang kebijakan ke ruleset dasar.
- Aman digabung dengan mod lain yang juga extension, selama tidak ada nama objek yang sama persis.
- Tidak mengubah aturan dasar, tidak menimpa unit/bangunan bawaan, dan tidak membutuhkan file game tambahan.
- Teknologi baru ditempatkan di kolom yang sudah ada agar pohon riset tetap rapi.
- Objek dan aset versi 1.1.0 tidak diubah; seluruh isi 1.2.0 ditambahkan di sampingnya.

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

- semua JSON valid dan bentuknya sesuai, termasuk `Policies.json`
- tidak ada nama ganda dalam satu kategori
- referensi internal mod tidak putus (termasuk prasyarat antar-kebijakan)
- setiap objek punya ikon di atlas mod (`game`, `Characters`, atau `Expansion`)
- cabang dan kebijakan `Jalan Arkanum` punya ikon `PolicyBranchIcons/` dan `PolicyIcons/`
- `Atlases.json` memuat `game`, `Characters`, dan `Expansion`
- koordinat atlas, ukuran PNG, dan file sumber konsisten untuk ketiga atlas
- setiap region `Characters.atlas` punya PNG sumber di `Images.Characters/`, dan setiap region `Expansion.atlas` punya PNG sumber di `Images.Expansion/`, berada dalam batas atlas, dan ukurannya cocok
- setiap `leaderName` punya potret `LeaderIcons/<leaderName>`
- setiap unit (lama maupun baru) punya sprite dasar, `-1`, dan `-2` di `TileSets/AbsoluteUnits/Units/` pada `Characters.atlas` atau `Expansion.atlas`
- `Characters.atlas` dan `Expansion.atlas` memakai filter `Nearest` agar pixel art tetap tajam
- berkas `screenshots/characters.png` dan `screenshots/expansion.png` ada dan merupakan PNG valid

Validasi penuh ruleset juga sudah dijalankan dengan mesin Unciv 4.22.14-patch1 dan menghasilkan **severity OK**.

> **Jika sprite unit tampak kosong di peta** padahal ikon unit muncul: pastikan ketiga pasangan atlas (`game`, `Characters`, `Expansion`) ada di root folder mod dan `Atlases.json` memuat ketiganya, lalu hapus folder mod lama dan salin ulang seluruh isi rilis 1.2.0. Jangan menyalin hanya folder `jsons/`; folder `Images.Expansion/` serta berkas atlasnya juga diperlukan. Saat pertama dijalankan, Unciv akan mengemas ulang atlas dari folder sumber `Images*` bila diperlukan.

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
│   ├── Policies.json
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
│           └── Units/       <- 14 unit lama × 3 variasi sprite
├── Images.Expansion/        <- sumber PNG atlas Expansion (1.2.0)
│   ├── BuildingIcons/
│   ├── ImprovementIcons/
│   ├── PolicyBranchIcons/
│   ├── PolicyIcons/
│   ├── ResourceIcons/
│   ├── UnitIcons/
│   ├── UnitPromotionIcons/
│   └── TileSets/
│       └── AbsoluteUnits/
│           └── Units/       <- 14 unit baru × 3 variasi sprite
├── scripts/
│   └── validate.mjs
├── screenshots/
│   ├── characters.png       <- pratinjau potret & sprite
│   ├── expansion.png        <- pratinjau Penjaga Elemen
│   └── icons.png
├── .github/workflows/ci.yml
├── Atlases.json
├── game.atlas
├── game.png
├── Characters.atlas
├── Characters.png
├── Expansion.atlas
├── Expansion.png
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
