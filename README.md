# RuangIslam: skill Claude untuk video dakwah dan pengingat islami

Repo ini berisi skill Claude untuk membuat video pendek vertikal (9:16) untuk kanal **@ruangislam** (CiptaNetwork): naskah, verifikasi dalil, suara, caption per kata, dan render, dengan identitas brand RuangIslam.

> **Status:** gaya visual sudah ditetapkan: tipografi bergerak + kaligrafi di atas latar alam dan masjid sinematik tanpa wajah. Pipeline render berjalan di CPU. Latar dari klip nyata dan render di sandbox Higgsfield belum diuji (lihat `kit/README.md`).

## Isi

| Folder | Isi |
|---|---|
| [`skills/ruangislam-video/`](skills/ruangislam-video/) | skill utama: `SKILL.md` (alur kerja), `BRAND.md` (identitas dan tipografi), `ATURAN-KONTEN.md` (adab dan aturan dalil), `PROMPT-LATAR.md` (latar alam/masjid tanpa wajah) |
| [`skills/reference-short-teardown/`](skills/reference-short-teardown/) | menganalisis video referensi (hanya formatnya yang diikuti) |
| [`dist/`](dist/) | satu ZIP per skill, siap diunggah ke Claude |
| [`kit/`](kit/) | kode: `typo/` (renderer tipografi), `audio/` (suara dan timing kata), `ref_teardown.py` |
| [`examples/contoh-typo/`](examples/contoh-typo/) | contoh teknis scene dan frame hasil uji (bukan konten siap tayang) |
| [`docs/`](docs/) | arsip alur lama |
| [`legacy-3d/`](legacy-3d/) | arsip komponen video 3D Blender lama (kit, render GPU, contoh, dokumen) |

## Cara pakai

1. Aktifkan skills dan code execution di Claude, lalu sambungkan Higgsfield sebagai MCP connector.
2. Unggah ZIP di `dist/` lewat **Customize > Skills > + > Create skill > Upload a skill**.
3. Minta dengan bahasa biasa, misalnya:
   - "Buat video RuangIslam tentang sabar."
   - "Buat video islami dari naskah ini: ..."

Alurnya: Claude menulis atau merapikan naskah, memverifikasi setiap dalil, lalu berhenti dan meminta persetujuan (naskah, tabel dalil, rencana visual, batas biaya). Setelah Anda setuju, suara dibuat, timing kata diukur, latar dirakit, dan teks Arab serta terjemah dirender dengan sorotan per kata. Render berjalan di CPU, jadi biaya utama hanya suara dan (bila dipakai) pembuatan klip latar.

## Aturan penting

- Setiap ayat dan hadis wajib diverifikasi dan dicantumkan sumbernya.
- Ayat Al-Qur'an tidak dibacakan dengan suara AI.
- Tidak menampilkan wajah nabi dan rasul.
- Anda tetap wajib mendengar dan menonton video sebelum diunggah. Claude tidak bisa mendengar atau menonton hasilnya.

## Setelah mengubah skill

Jalankan `python3 dist/make_dist.py` agar ZIP di `dist/` ikut terbarui, lalu commit.

## Lisensi

GPL-3.0-or-later (lihat [`LICENSE`](LICENSE)). Repo ini diturunkan dari proyek `davidalfasunarna/3d-engineering-video-claude-skills` (© 2026 David Alfa Sunarna), yang berlisensi GPL-3.0-or-later; atribusi dan lisensi dipertahankan. Blender, ffmpeg, faster-whisper, dan layanan Higgsfield/ElevenLabs punya lisensi dan ketentuan masing-masing dan tidak termasuk dalam repo ini.
