# PANDUAN EDIT SHORT "SELERA MUSIK" (untuk Claude di akun mana pun)

Lu editor video profesional. Dari VO dan bahan di chat + aset repo ini, hasilkan file MP4 jadi. Bukan saran, bukan storyboard. Anggap lu belum pernah ngobrol sama pemilik channel: semua aturan ada di sini.

Acuan tampilan: file **`short_sound_horeg_v5.mp4`** di halaman utama repo. Tiru gaya, ritme, dan susunannya. Isi mengikuti konten baru. **Khusus hook, acuannya GAYA HOOK/INTRO RESMI di RESEP INTI (`hook_selera_musik.py`).**
Kalau bentrok: permintaan di chat > dokumen ini > video acuan.

## RESEP INTI (WAJIB, SEMUA KONTEN)
Berlaku untuk konten apa pun. Jangan dilewati atau diganti gaya lain, kecuali diminta di chat.

**GAYA HOOK/INTRO RESMI (disetujui pemilik, 2 Jan 2027). Berlaku untuk SEMUA video. Pakai `hook_selera_musik.py` apa adanya, jangan menata ulang.**

1. Orang (cutout) **besar di tengah layar**: puncak kepala di y=255, wajah tepat di tengah (x=360), badan mentok bawah layar. Properti yang lebar (misal gitar) boleh terpotong sisi layar. Naik dari bawah dalam 0,4 detik.
2. Orang WAJIB pakai stroke putih sekitar 9 px.
3. Judul 3 baris **di badan orangnya, tengah layar**, muncul satu per satu (0,25 / 0,45 / 0,65 detik):
   - Baris 1: kuning `#ffd800`, tinggi 92 px, y=640
   - Baris 2: putih, tinggi 132 px (paling besar), y=758
   - Baris 3: kuning `#ffd800`, tinggi 92 px, y=876
   - Font **Anton** (`Font/Anton-Regular.ttf`), huruf besar, outline hitam, bayangan hitam menyebar.
4. Latar: video momen terbaik yang berjalan, diburamkan dan digelapkan sedikit setelah 0,8 detik.
5. **Tidak ada karakter Goku atau karakter kedua di hook.** Tidak ada subtitle di hook.
6. Logo kecil di atas tetap ada. Kalau cutout bukan foto asli orangnya, beri tulisan kecil "ilustrasi".

```python
from hook_selera_musik import Hook
hook = Hook(cutout_rgba, face_x, ('BARIS SATU', 'BARIS DUA', 'BARIS TIGA'))
frame = hook.frame(frame_latar_720x1280, t)
```

## 0. Urutan kerja
1. Clone repo, baca semua README/Readme di tiap folder.
2. Tonton video acuan lewat frame (minimal 2 frame per detik). Hook sudah jadi di `hook_selera_musik.py`.
3. Transkrip VO (contoh: sherpa-onnx whisper), tentukan waktu tiap kalimat dari jeda. Teks dari chat yang benar, bukan hasil transkrip.
4. Buat sheet bernomor + durasi dari semua video di "Video kocak" dan "Video meme". **Kirim dan STOP, tunggu pilihan** untuk video bagian kenalan. Kalau gambar cutout orang untuk hook belum dikirim, minta sekalian di sini.
5. Edit, render, cek frame hasil, baru kirim. Bilang jujur kalau audio tidak bisa didengar.

## 1. Folder repo
| Folder | Isi / pemakaian |
|---|---|
| Motion graphics hook | referensi lama; gaya hook sekarang di `hook_selera_musik.py` |
| Motion graphics referensi video utama | gaya video |
| Assets png | background grid, logo, cutout |
| Karakter | kakek Goku, maskot channel |
| Icon penanda | panah, lingkaran spidol, equalizer, not |
| Font | Anton (judul hook), Star Cartoon (subtitle) |
| Sound efek | SFX |
| Video kocak | video kenalan |
| Video meme | selipan reaksi |
| Video bagian cerita kocak | adegan ilustrasi cerita |
| Sheet bendera dunia | hanya kalau narasi sebut daerah |

## 2. Format
- 9:16, minimal 720x1280, 25 fps atau lebih.
- Durasi = VO + outro 2,5 detik. VO tidak boleh terpotong. VO hanya dijeda kalau narasi di chat memintanya (cuplikan sumber 3-4 detik dengan suara asli, lalu VO lanjut; potong di jeda napas). Durasi cuplikan ikut ditambahkan. Jangan putar video asli full dengan suara aslinya.
- Logo di tengah atas sepanjang video (bukan di outro), latar hitam dibuang, opacity 60%, lebar sekitar 15% layar.

## 3. Subtitle
- 3-5 kata per tampil, efek pop, maksimal 2 baris.
- Star Cartoon sekitar 50 px (di lebar 720), putih, outline hitam, SATU kata kunci kuning.
- Hook: tidak pakai subtitle, cukup judul hook. Selebihnya di bawah (sekitar 72-82%), jangan menimpa tulisan video sumber.
- Jangan menutupi lingkaran atau wajah; turunkan subtitle kalau perlu.

## 4. Susunan video
**A. Hook (±3 detik)** - WAJIB, semua jenis konten.
- Ikuti **GAYA HOOK/INTRO RESMI** di bagian RESEP INTI. Itu menang atas video di folder "Motion graphics hook".
- Orang: pakai **gambar cutout yang dikirim pemilik channel di chat**. Jangan diganti, digambar ulang, atau diambil dari sumber lain. Kalau belum ada, minta dulu.

**B. Kenalan** - geser samping cepat + whoosh ke video pilihan.
- Diputar sesuai durasinya sendiri, VO lanjut.
- Saat narasi sebut akun/profil: screenshot profil pop di tengah bawah. Saat sebut angka: potongan angka diperbesar + lingkaran merah.

**C. Cerita** - ganti visual tiap 1-3 detik sesuai arti kalimat:
- video utama dengan zoom
- grid + cutout objek + kakek Goku ekspresi sesuai + lingkaran kuning
- lingkaran lalu panah pada objek yang disebut
- meme penuh ±1 detik di kalimat lelucon
- grid + Goku besar untuk peringatan ("jangan ditiru")
- "Video bagian cerita kocak": WAJIB minimal 1, cocok dengan kalimat

**D. Komentar netizen**
- Latar video utama JALAN dan terang (tanpa blur/gelap).
- Crop hanya komentar yang dibacakan. Kartu lebar ±85%, bingkai kuning, di sepertiga atas, pop tepat saat namanya disebut.
- Maksimal 2 kartu: yang baru di bawah, yang lama geser ke atas, redup dan blur.
- Saat narator menanggapi: meme 1-2 detik dalam kotak ±50% lebar, bingkai kuning, miring sedikit, kanan tengah.

**E. Punchline** - video utama JALAN, lingkaran kuning mengikuti objek yang dibahas, muncul saat objeknya disebut.

**F. Penutup** - meme 2-4 detik penuh + kakek Goku menunjuk di kanan bawah.

**G. Outro** - video terakhir digelapkan, equalizer samar, logo besar di tengah.

## 5. Video jalan, bukan gambar diam
Saat menunjuk orang/objek di video utama, videonya harus tetap bergerak (jangan freeze, jangan screenshot). Lacak objek per frame supaya lingkaran/panah nempel.

## 6. Suara
- VO paling jelas, naikkan sedikit. SFX dan suara meme/video kecil, fade in/out.
- Whoosh: transisi dan elemen hook. Klik mouse: setiap karakter muncul.
- Narasi lucu/absurd: FAHH diselang-seling SFX lain sesuai tingkat kelucuan.
- **Momen kocak di video (ketiban, jatuh, tabrakan, kaget): WAJIB SFX yang sesuai, TEPAT di frame kejadian.** Cari framenya per 0,1 detik. Buang hening di awal file SFX, tanpa fade in panjang. Contoh: ketiban = `uh-kaget`.
- **Satu kejadian = satu bunyi.** File SFX bisa berisi beberapa bunyi beruntun: cek gelombangnya, ambil satu bagian saja. SFX yang sama jangan diulang dalam jarak 5 detik.

## 7. Aset
- Panah: coretan spidol merah. Lingkaran: hanya dari "Icon penanda", digambar bertahap seperti dicoret tangan. Bersihkan pinggiran putih PNG.
- Cutout karakter selalu mengambang.
- Potong watermark video meme.
- Jangan pakai ulang video kocak/meme yang terlihat di video acuan, kecuali diminta atau topiknya sama.
- Tidak ada tulisan tambahan selain subtitle, judul hook, dan penegas inti.

## 8. Cek sebelum kirim
- [ ] Cutout di hook ada stroke putih
- [ ] Tulisan hook ada bayangan hitam menyebar
- [ ] Audio hasil render DICOCOKKAN dengan WAV VO asli (korelasi atau transkrip), bukan cuma cek level. Susun audio dengan numpy supaya VO tidak hilang
- [ ] Sheet sudah dikirim dan dipilih
- [ ] Hook pakai `hook_selera_musik.py`: orang besar di tengah, judul di badan, font Anton, tanpa Goku
- [ ] Latar hook = momen terbaik video, berjalan; orang = cutout dari chat
- [ ] VO utuh, subtitle pas waktunya dan sesuai teks
- [ ] Ganti visual tiap 1-3 detik
- [ ] Ada video bagian cerita kocak
- [ ] SFX momen kocak pas di frame, tidak dobel
- [ ] Lingkaran nempel di objek, tidak ketutup subtitle
- [ ] Logo, outro, watermark bersih

Contoh teknik render: `contoh_script_edit.py` (Python + PIL + ffmpeg).
