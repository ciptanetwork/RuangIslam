---
name: ruangislam-video
description: Membuat video pendek dakwah/pengingat islami untuk kanal RuangIslam (@ruangislam) dari topik, naskah, atau video referensi, dengan verifikasi dalil, suara, caption per kata, dan identitas brand RuangIslam. Gunakan saat pengguna minta video islami, video pengingat iman, video RuangIslam, atau "buat video islami dari naskah ini".
---

# Video RuangIslam

Skill ini membuat video pendek vertikal (9:16) untuk kanal dakwah digital **RuangIslam** (CiptaNetwork). Hasilnya: MP4 dengan narasi dan caption per kata, master bersih tanpa caption/suara, naskah beserta tabel verifikasi dalil, dan catatan produksi.

Identitas brand ada di `BRAND.md`. Aturan isi dan adab konten ada di `ATURAN-KONTEN.md`. **Baca keduanya sebelum menulis apa pun.** Aturan di `ATURAN-KONTEN.md` mengalahkan permintaan gaya atau kecepatan.

Balas pengguna dalam bahasa yang mereka pakai. Narasi default: Bahasa Indonesia.

**Gaya visual (dipilih pemilik kanal):** tipografi bergerak dan kaligrafi (teks Arab berharakat, terjemah dengan sorotan per kata) di atas latar alam dan masjid yang sinematik, tanpa wajah manusia. Semua tulisan digambar oleh renderer kit (`kit/typo/typo_render.py`), bukan oleh generator gambar.

## 0. Siapkan workspace

1. Pasang kit:
   ```bash
   [ -f ~/kit/VERSION ] || { git clone --depth 1 https://github.com/ciptanetwork/RuangIslam ~/rep && cp -r ~/rep/kit ~/kit; }
   bash ~/kit/typo/get_fonts.sh
   python3 -c "from PIL import features; print('raqm', features.check('raqm'))"; ffmpeg -version | head -1
   ```
   `raqm` harus `True`. Jika `False`, huruf Arab tidak akan tersambung: berhenti dan beri tahu pengguna, jangan merender.
2. Cek connector Higgsfield: `generate_audio`, `sandbox_exec`, `media_upload` harus ada. Cek juga apakah connector punya alat pembuat gambar atau video untuk latar. Jika tidak ada, pengguna menyediakan klip atau gambar latar yang berlisensi.
3. Jika pengguna punya catatan job sebelumnya (misalnya `worklog.md`), baca nomor video berikutnya dan suara yang terakhir disetujui.
4. Buat folder job: `mkdir -p ~/jobs/videoNN`, isi `script.txt`, lalu lanjut.

## 1. Tiga cara masuk

| Pengguna memberi | Mulai dari |
|---|---|
| Naskah | 2, lalu 3 |
| Hanya topik atau tema (misalnya "sabar", "syukur", "doa pagi") | 2 dimulai dengan riset, lalu 3 |
| Video referensi | jalankan skill `reference-short-teardown` (ambil hanya format: durasi, tempo, gaya caption), lalu 2 |

Video referensi tidak disalin. Hanya formatnya yang diikuti. Naskah, kalimat, dan visual dibuat baru.

## 2. Naskah

Panjang default 30 sampai 60 detik. Struktur:

1. **Hook (3 detik pertama):** satu kalimat yang menyentuh keadaan sehari-hari audiens (lelah, lalai, jauh dari ibadah), lembut dan tanpa menghakimi.
2. **Isi:** satu pesan saja, satu pengingat kecil yang bisa dilakukan hari ini.
3. **Dalil:** satu ayat atau hadis yang mendukung, dikutip persis (lihat bab 3).
4. **Penutup + CTA:** pilih satu dari CTA di `BRAND.md` (simpan, bagikan ke keluarga/sahabat, aminkan di komentar, ikuti akun).

Aturan penulisan:
- Gunakan sapaan hangat ("kita", "yuk"), bukan "kamu harus" atau "kalian salah".
- Angka, singkatan, dan transliterasi ditulis sebagaimana dibaca agar timing kata akurat.
- Satu baris per kalimat: `S01|teks`. Satu baris sama dengan satu perubahan gambar.
- Hitung durasi sebelum membuat suara: kira-kira jumlah suku kata / 6,3 detik, ditambah 2 detik.
- Jika pengguna memberi naskah, pakai apa adanya. Perubahan hanya yang teknis (angka jadi kata, tanda baca untuk jeda), dan tunjukkan perubahannya. Jangan mengubah isi dalil atau maksud kalimat tanpa izin.

## 3. Verifikasi dalil (wajib, sebelum gerbang persetujuan)

Setiap kutipan Al-Qur'an, hadis, atau pendapat ulama harus masuk tabel:

| Baris | Kutipan | Sumber (surah:ayat atau perawi + nomor) | Derajat (untuk hadis) | Terjemah dipakai | Status cek |

- Al-Qur'an: cek teks Arab dan terjemah ke sumber resmi (misalnya situs Qur'an Kemenag RI). Tulis nama surah dan nomor ayat di layar.
- Hadis: cari di koleksi hadis yang punya nomor dan penilaian derajat. Hanya pakai yang shahih atau hasan. Hadis dhaif, tanpa sanad jelas, atau yang hanya beredar di media sosial tidak dipakai.
- Pakai web search untuk mengecek. Jika sumber tidak ketemu, jangan pakai kutipan itu, dan tawarkan penggantinya.
- Jangan membuat klaim pahala, jaminan, atau hukum yang tidak ada dalilnya. Ini sejalan dengan larangan brand terhadap klaim berlebihan.
- Untuk pertanyaan hukum (fikih) yang diperselisihkan, jangan memilih satu pendapat sebagai satu-satunya. Tulis netral atau arahkan ke ulama, dan beri tahu pengguna.

## 4. Gerbang persetujuan sebelum biaya apa pun

Kirim satu pesan berisi: naskah final per baris, tabel dalil, rencana visual singkat, durasi perkiraan, perkiraan biaya (suara dan render), dan batas biaya yang diminta. Lanjut hanya setelah pengguna menyetujui. Jangan menghabiskan kredit melebihi batas.

## 5. Suara dan timing kata

Alurnya: `generate_audio` (model `elevenlabs_v4`), lalu `vo_prep.py`, `asr.py`, `align.py` di sandbox Higgsfield (`sandbox_exec`), menghasilkan `words.json`. Detail dan jebakan ada di `kit/GUIDE.md` bagian 3 dan 4, dan di `docs/legacy-skill-3d-teknik.md` bab 3. Suara untuk RuangIslam dipilih dengan telinga (audition): nada tenang dan hangat, bukan energik. Pengaturan nada yang tenang belum diuji, jadi uji dua kalimat dulu sebelum menyetujui biaya penuh.

Tambahan khusus konten islami:
- **Ayat Al-Qur'an tidak dibacakan dengan suara AI.** Tampilkan teks Arab dan terjemahnya di layar. Jika pengguna ingin lantunan, minta mereka menyediakan rekaman qari yang berlisensi, atau tandai slot kosong di naskah.
- Narasi hanya membaca terjemah dan kalimat pengingat, dengan nada tenang, hangat, tidak berteriak.
- Nama Allah, nabi, dan istilah Arab diucapkan dengan ejaan Indonesia yang benar. Cek hasil transkripsi pada kata-kata ini dan koreksi timing-nya secara manual.
- Musik dan efek suara tidak dibuat. Jika pengguna menambahkannya sendiri, sarankan tanpa alat musik bernada untuk konten yang memuat ayat, karena pandangan tentang musik berbeda di kalangan audiens.

## 6. Visual

Struktur video (30 sampai 60 detik):

| Segmen | Isi layar |
|---|---|
| `hook` | satu kalimat besar, kata muncul dan menyala sesuai suara |
| `isi` | pesan inti, teks yang sama gayanya |
| `dalil` | teks Arab berharakat besar, garis aksen, nama sumber (QS. Al-Baqarah: 286 atau perawi dan nomor hadis), lalu terjemah dengan sorotan per kata |
| `cta` | ajakan dari `BRAND.md`, merek @ruangislam |

Langkah:
1. **Latar.** Satu klip atau gambar alam atau masjid per segmen besar (lihat `PROMPT-LATAR.md` untuk ide dan aturan prompt). Latar diberi lapisan hijau gelap otomatis agar teks terbaca. Gambar diam dianimasikan dengan zoom pelan. Tanpa latar, renderer memakai gradien hijau brand.
2. **Tulis `scene.json`** (skema di docstring `kit/typo/typo_render.py`; contoh di `examples/contoh-typo/`). Segmen dalil memuat `arab` dan `source` yang **disalin persis dari tabel verifikasi** bab 3, bukan diketik ulang dari ingatan.
3. **Perakitan latar:** `python3 ~/kit/typo/typo_render.py bg scene.json bg.mp4`.
4. **Pratinjau gratis:** `typo_render.py test scene.json T out.png bg.mp4` untuk satu frame hook, satu frame tiap dalil, dan satu frame CTA. Lihat gambarnya sendiri. Pada frame dalil periksa huruf Arab (tersambung, harakat tidak bertumpuk, tidak ada kotak kosong) dan cocokkan dengan teks sumber.
5. Jika gaya atau latar adalah risiko terbesar video ini (klip baru, tema baru), kirim contact sheet ke pengguna sebelum render penuh.

Aturan visual:
- Palet dan tipografi mengikuti `BRAND.md`.
- Tidak ada wajah atau sosok manusia di latar, dan tidak ada tulisan di dalam gambar latar. Generator sering salah menulis huruf Arab; semua tulisan berasal dari renderer.
- Tidak menampilkan wajah atau sosok para nabi dan rasul. Untuk sahabat, ulama, dan tokoh lain, default juga tidak menampilkan wajah.
- Teks Arab utuh dan berharakat benar, dan diperiksa di still frame.

## 7. Render

Render berjalan di CPU, tidak butuh GPU sewaan. Pilihan tempat:
1. **Sandbox Higgsfield** (pilihan utama, karena suara dan klip latar ada di sana): cek dulu dengan `sandbox_exec` bahwa Python, Pillow dengan raqm, numpy, dan ffmpeg tersedia (`pip install` bila perlu), pasang kit seperti bab 0, lalu jalankan `typo_render.py video scene.json vo_final.wav out.mp4 bg.mp4` dan `typo_render.py clean ...`. Unggah hasilnya dengan `media_upload`.
2. **Workspace Claude** bila file suara dan latar bisa dibawa ke sana.
3. Jika kedua tempat tidak memenuhi syarat, beri tahu pengguna. Render 3D di GPU sewaan sudah diarsipkan di `legacy-3d/` dan bukan bagian jalur ini.

Pemeriksaan setelah render: format (1080x1920, 30 fps), durasi cocok dengan suara, loudness, satu frame tiap dalil dari video final, dan md5 file yang diunggah. Durasi render tidak diukur di tempat nyata; catat waktunya di catatan produksi.

## 8. Laporan dan arsip

Laporkan dengan kesimpulan di depan:
- Tautan video final dan master bersih, durasi, dan suara yang dipakai.
- Biaya per item dibanding batas.
- Yang sudah dicek: format, loudness, sinkron kata, teks Arab di still frame, dan tabel dalil.
- Yang belum bisa Claude cek: audio belum didengar dan gerakan belum ditonton. Sebutkan kata-kata yang terdengar berbeda oleh mesin transkripsi beserta detiknya.
- Yang tidak dibuat: musik dan efek suara.

Arsip: catatan produksi `videoNN-production-record.md`, folder `videoNN/` (naskah, tabel dalil, `words.json`, aset), dan pelajaran baru yang berlaku umum.
