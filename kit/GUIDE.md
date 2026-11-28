# Panduan kit (tipografi RuangIslam)

## 1. Scene
`scene.json` mendefinisikan segmen (`hook`, `isi`, `dalil`, `cta`), latar, dan lokasi `words.json`. Skema lengkap ada di docstring `typo/typo_render.py`. Naskah ditulis per baris `S01|teks`; baris dalil diberi id `D01`, `D02` dan memuat `arab` + `source`.

## 2. Pratinjau (gratis, CPU)
`typo_render.py test scene.json T out.png [bg.mp4]` menghasilkan satu frame. Periksa setidaknya: satu frame hook, satu frame tiap dalil, satu frame CTA. Pada frame dalil, periksa huruf Arab (tersambung, harakat tidak bertumpuk, tidak ada kotak kosong) dan bandingkan dengan teks sumber di tabel verifikasi.

## 3. Suara
Model Eleven v4 lewat `generate_audio`; bahasa mengikuti teks; tidak ada kontrol kecepatan. Biaya sekitar 0,47 kredit per 100 karakter per take (ukuran lama, cek ulang dengan `estimate_audio_cost`). `vo_prep.py` merapikan jeda dan mempercepat paling banyak 1,10x. Untuk RuangIslam suara dipilih dengan telinga lewat `audition.py`: nada tenang dan hangat, bukan energik. Preset dan tag nada untuk gaya tenang **belum diuji**; uji dua kalimat dulu. Tempo Indonesia tanpa tag sekitar 4,6 suku kata per detik.

Ayat Al-Qur'an tidak dibacakan suara AI. Segmen `dalil` memakai jeda (diam) selama ayat tampil, lalu terjemahnya dibaca. Jika pengguna menyediakan rekaman qari berlisensi, tempatkan pada jeda itu.

## 4. Timing kata
`asr.py` + `align.py` menghasilkan `words.json`. Angka dan singkatan yang ditranskripsi tidak persis perlu dikoreksi manual. Nama Allah, nabi, dan istilah Arab dalam terjemah: cek hasil transkripsi.

## 5. Jebakan
- Raqm tidak ada: huruf Arab terpisah-pisah. Hentikan, jangan merender.
- Generator gambar atau video sering salah menulis huruf Arab. Jangan minta tulisan di dalam latar; semua tulisan berasal dari renderer.
- Warna hijau menggelap bila matriks warna tidak eksplisit: renderer sudah memaksa BT.709.
- Zona aman TikTok/Instagram: pusat teks sekitar 43% tinggi layar dan merek di y=1500, di atas area tombol bawah.
