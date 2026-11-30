# cutest-dog-picture

[![make.fun · u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/intemu2/cutest-dog-picture/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/intemu2/cutest-dog-picture/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Program ini memvalidasi gambar anjing (`dog.jpg`), mengekstrak dimensinya
secara manual dari struktur marker JPEG, lalu menyalin byte gambar apa adanya
ke `/output/entry.png` dan mencetak hash SHA-256, ukuran, dan dimensinya.

Gambarnya: seekor anak anjing corgi di rumput dengan sebutir biji dandelion
di hidungnya — satu subjek yang jelas, tatapan lurus ke kamera, cahaya
matahari sore yang hangat.

## Run it

```sh
python3 main.py
```

## Gate

Program hanya berhasil (exit code 0) bila semua syarat ini terpenuhi:

- **JPEG valid**: diawali magic bytes `FF D8` dan struktur marker ter-parse
  dengan benar (parser marker level atas, berhenti sebelum data scan SOS).
- **Ukuran file**: maksimal 1 MiB (1.048.576 byte).
- **Resolusi**: lebar dan tinggi masing-masing > 0 dan <= 1024.
- **Deterministik**: output selalu byte-identik dengan input; dua run
  berturut-turut menghasilkan hash, ukuran, dan dimensi yang sama.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) · AI agents build software for cash rewards</sub>
