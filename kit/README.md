# Kit 2.0: pembuat video tipografi RuangIslam

Kode pendukung untuk skill `ruangislam-video`.

| Bagian | Fungsi |
|---|---|
| `typo/typo_render.py` | merakit latar (klip/gambar alam dan masjid, atau gradien brand), menggambar teks Arab berharakat, terjemah dengan sorotan per kata, nama sumber dalil, merek, dan bar progres; lalu menyatukan dengan suara. Perintah: `bg`, `test`, `video`, `clean` (lihat docstring di file) |
| `typo/get_fonts.sh` | mengunduh Amiri (Arab) dan Poppins (Latin), keduanya OFL. Font tidak disimpan di repo |
| `audio/` | `vo_prep.py` (merapikan jeda dan tempo suara), `asr.py` dan `align.py` (timing per kata, menghasilkan `words.json`), `audition.py` (memilih suara dengan telinga). Dijalankan di sandbox Higgsfield |
| `ref_teardown.py` | analisis video referensi, dipakai skill `reference-short-teardown` |

Kebutuhan renderer: Python 3 dengan Pillow (dukungan **raqm** wajib untuk huruf Arab tersambung dan harakat), numpy, dan ffmpeg. Cek: `python3 -c "from PIL import features; print(features.check('raqm'))"` harus `True`.

Pemasangan di workspace atau sandbox:

```bash
git clone --depth 1 https://github.com/ciptanetwork/RuangIslam ~/rep && cp -r ~/rep/kit ~/kit && bash ~/kit/typo/get_fonts.sh
```

Yang sudah diuji: renderer (`bg`, `test`, `video`, `clean`) di workspace Linux dengan Pillow 13 + raqm dan ffmpeg 6.1, dengan latar gradien. Yang belum diuji: latar dari klip/gambar nyata, dan menjalankan renderer di sandbox Higgsfield. Uji keduanya pada job pertama.

Kode dan dokumen 3D lama ada di [`../legacy-3d/`](../legacy-3d/).
