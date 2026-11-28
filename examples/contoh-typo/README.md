# Contoh teknis: video tipografi RuangIslam

**Ini sampel uji teknis, bukan konten siap tayang.** Kata-kata, ayat, dan timing dibuat hanya untuk menguji renderer. Ayat dan terjemahnya belum lewat tabel verifikasi dalil (lihat `skills/ruangislam-video/SKILL.md` bab 3), jadi jangan dipublikasikan apa adanya.

Menjalankan (dari folder ini, setelah `bash ../../kit/typo/get_fonts.sh`):

```bash
python3 ../../kit/typo/typo_render.py bg    scene.json bg.mp4
python3 ../../kit/typo/typo_render.py test  scene.json 6.0 frame.png bg.mp4
python3 ../../kit/typo/typo_render.py video scene.json vo.wav out.mp4 bg.mp4
python3 ../../kit/typo/typo_render.py clean scene.json clean.mp4 bg.mp4
```

Hasil uji: MP4 1080x1920, 30 fps, BT.709, durasi 14 detik, dengan latar gradien brand. `preview/` berisi dua frame contoh. Latar alam/masjid diganti lewat daftar `bg` di `scene.json`.
