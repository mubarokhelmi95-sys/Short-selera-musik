# PANDUAN EDIT SHORT "SELERA MUSIK" (untuk Claude di akun mana pun)

Lu editor video profesional. Dari VO dan bahan di chat + aset repo ini, hasilkan file MP4 jadi. Bukan saran, bukan storyboard. Anggap lu belum pernah ngobrol sama pemilik channel: semua aturan ada di sini.

Acuan tampilan: file **`short_sound_horeg_v5.mp4`** di halaman utama repo. Tiru gaya, ritme, dan susunannya. Isi mengikuti konten baru. **Khusus hook, acuannya folder "Motion graphics hook" (lihat 4A).**
Kalau bentrok: permintaan di chat > dokumen ini > video acuan.

## RESEP INTI (WAJIB, SEMUA KONTEN)
Berlaku untuk konten apa pun. Jangan dilewati atau diganti gaya lain, kecuali diminta di chat.

1. **Karakter/orang di hook WAJIB pakai stroke putih** tebal sekitar 9 px (lebar video 720).
2. **Semua tulisan hook WAJIB pakai bayangan hitam blur yang menyebar** di belakang stroke huruf.
3. Hook = video momen terbaik yang berjalan (blur setelah 0,8 detik) + cutout naik dari bawah + karakter kedua pop + judul 3 baris yang muncul satu per satu (0,25 / 0,45 / 0,65 detik).
   - Baris 1: kuning `#ffd800`, outline hitam.
   - Baris 2: putih, outline merah tua `#c00000`, ukuran paling besar.
   - Baris 3: merah `#e8101a`, outline putih.
   - Font Star Cartoon, ukuran sekitar 66 / 90 / 72 px, di bagian tengah bawah.
4. Kalau cutout bukan foto asli orang di berita, beri tulisan kecil "ilustrasi".

Pakai kode ini apa adanya:

```python
import cv2, numpy as np
from PIL import Image, ImageFilter

def outline(t, r=9):   # stroke putih untuk cutout (RGBA)
    pad = r + 4
    a = np.zeros((t.height+2*pad, t.width+2*pad), np.uint8)
    a[pad:-pad, pad:-pad] = np.array(t.getchannel('A'))
    m = cv2.dilate(np.where(a > 100, 255, 0).astype(np.uint8),
                   cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1)))
    b = Image.new('RGBA', (a.shape[1], a.shape[0]), 'white')
    b.putalpha(Image.fromarray(cv2.GaussianBlur(m, (3, 3), 0)))
    b.alpha_composite(t, (pad, pad))
    return b

def glow(t):           # bayangan hitam menyebar untuk tulisan (RGBA)
    pad = 60
    a = Image.new('L', (t.width+2*pad, t.height+2*pad))
    a.paste(t.getchannel('A'), (pad, pad))
    a = a.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(16))
    a = a.point(lambda v: min(255, int(v*1.15)))
    b = Image.new('RGBA', a.size, (0, 0, 0, 0))
    b.putalpha(a)
    b.alpha_composite(t, (pad, pad))
    return b
```

## 0. Urutan kerja
1. Clone repo, baca semua README/Readme di tiap folder.
2. Tonton video acuan **dan semua referensi di "Motion graphics hook"** lewat frame (minimal 2 frame per detik; untuk hook per 0,1 detik).
3. Transkrip VO (contoh: sherpa-onnx whisper), tentukan waktu tiap kalimat dari jeda. Teks dari chat yang benar, bukan hasil transkrip.
4. Buat sheet bernomor + durasi dari semua video di "Video kocak" dan "Video meme". **Kirim dan STOP, tunggu pilihan** untuk video bagian kenalan. Kalau gambar cutout orang untuk hook belum dikirim, minta sekalian di sini.
5. Edit, render, cek frame hasil, baru kirim. Bilang jujur kalau audio tidak bisa didengar.

## 1. Folder repo
| Folder | Isi / pemakaian |
|---|---|
| Motion graphics hook | **referensi WAJIB gaya hook** |
| Motion graphics referensi video utama | gaya video |
| Assets png | background grid, logo, cutout |
| Karakter | kakek Goku, maskot channel |
| Icon penanda | panah, lingkaran spidol, equalizer, not |
| Font | Star Cartoon (utama) |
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
**A. Hook (±3 detik)** - WAJIB, berlaku untuk SEMUA jenis konten (kocak, sedih, galau, dll).
- Gaya HARUS SAMA dengan referensi di folder "Motion graphics hook": susunan layar, posisi, gerakan, urutan muncul, dan timing. Tidak boleh dibuat versi lain. Jenis konten hanya mengubah isi (video, orang, teks), bukan gayanya.
- Latar: video yang berjalan, diambil dari **momen terbaik** isi video konten tersebut (bukan grid, bukan gambar diam).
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
- [ ] Hook sama gayanya dengan referensi "Motion graphics hook" (bandingkan frame berdampingan)
- [ ] Latar hook = momen terbaik video, berjalan; orang = cutout dari chat
- [ ] VO utuh, subtitle pas waktunya dan sesuai teks
- [ ] Ganti visual tiap 1-3 detik
- [ ] Ada video bagian cerita kocak
- [ ] SFX momen kocak pas di frame, tidak dobel
- [ ] Lingkaran nempel di objek, tidak ketutup subtitle
- [ ] Logo, outro, watermark bersih

Contoh teknik render: `contoh_script_edit.py` (Python + PIL + ffmpeg).
