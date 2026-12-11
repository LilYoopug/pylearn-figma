# REPORT — PyLearn -> FigCraft (35 frame, 1 halaman "PyLearn Screens")
Font: DIN (din-bold.woff repo) + JetBrains Mono (--mono repo), dimuat nyata (bukan fallback). "Perhatian:" oranye dan komentar kode italic via text.style (post.py).
Metrik = rata-rata selisih piksel vs referensi (0-255). match <2.5, minor <6, diff >=6.

| screen | status | mean diff |
|---|---|---|
| 01 | match | 1.01 |
| 02 | minor | 2.68 |
| 03 | match | 1.71 |
| 04 | match | 1.56 |
| 05 | minor | 3.82 |
| 06 | match | 1.31 |
| 07 | match | 0.70 |
| 08 | minor | 3.40 |
| 09 | match | 1.77 |
| 10 | match | 2.37 |
| 11 | match | 2.24 |
| 12 | match | 2.36 |
| 13 | minor | 5.56 |
| 14 | match | 1.60 |
| 15 | match | 1.45 |
| 16 | match | 1.27 |
| 17 | match | 1.95 |
| 18 | match | 1.34 |
| 19 | match | 1.73 |
| 20 | minor | 5.48 |
| 21 | match | 1.88 |
| 22 | minor | 3.81 |
| 23 | minor | 2.88 |
| 24 | minor | 5.79 |
| 25 | minor | 2.78 |
| 26 | match | 2.23 |
| 27 | minor | 3.24 |
| 28 | minor | 3.24 |
| 29 | minor | 3.26 |
| 30 | minor | 4.12 |
| 31 | minor | 5.38 |
| 32 | minor | 5.00 |
| 33 | minor | 3.47 |
| 34 | match | 0.09 |
| 35 | match | 0.72 |

## Sisa selisih
- Selisih kecil teks/ikon; kode mono lebih tipis dari referensi.
- Inset shadow tile & animasi: UNSUPPORTED di CLI.
