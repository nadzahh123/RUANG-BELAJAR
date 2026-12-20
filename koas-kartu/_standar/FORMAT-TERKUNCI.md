# FORMAT KARTU KLINIS (TERKUNCI, berlaku untuk SEMUA kartu)

Header: `title:` (sama persis dengan nama di daftar), `stase:`, `ref:`.

Bagian wajib, urutan dan judul tetap (akhiran setelah titik dua boleh ditambah hanya di bagian 2 dan 5):
1. Definisi dan epidemiologi
2. Anatomi dan fisiologi normal: <topik>
3. Etiologi dan faktor pencetus
4. Faktor risiko
5. Patofisiologi: <ringkasan>
6. Klasifikasi
7. Manifestasi klinis
8. Anamnesis
9. Pemeriksaan fisik
10. Pemeriksaan penunjang
11. Diagnosis dan diagnosis banding
12. Tatalaksana
13. Pencegahan dan tatalaksana jangka panjang
14. Farmakologi dan penulisan resep (14.1 obat dan cara kerja molekul, 14.2 cara menulis resep, 14.3 Monografi obat gaya MIMS 15 butir berurutan)
15. Edukasi dan terapi non-farmakologis
16. Komplikasi
17. Prognosis
18. Kapan merujuk dan contoh SBAR
19. Kasus latihan (+ prompt roleplay GPT)
20. Rujukan gambar dan bacaan di buku

Aturan isi: paragraf gaya Buku Belajar; istilah dijelaskan di tempat; gambar di hampir tiap subbab (anatomi wajib, bukan gambar buatan sendiri); setiap pernyataan langsung diikuti alasannya di kalimat berikutnya; kedalaman molekuler (dugaan ditandai); MIMS 15 butir: generik+kandungan, merek, klasifikasi MIMS, golongan, ATC, indikasi, dosis, sebelum/sesudah makan, kontraindikasi, perhatian khusus, efek samping, interaksi, kehamilan/menyusui, sediaan+kemasan, penyimpanan. Target minimal ~9.000 kata dan 9 gambar.

## Sub-bagian TERKUNCI (judul dan urutan sama persis di semua kartu; akhiran boleh ditambah setelah judul baku)
- **8** Anamnesis: 8.1 Pertanyaan yang harus ditanyakan; 8.2 Tanda bahaya (*red flags*)
- **11** Diagnosis: 11.1 Kriteria diagnosis; 11.2 Diagnosis banding
- **14** Farmakologi: 14.1 Obat dan cara kerjanya di tingkat molekul; 14.2 Prinsip pemilihan obat; 14.3 Singkatan resep dalam bahasa Latin (teks baku sama di semua kartu); 14.4 Contoh resep (isi: #### Resep 1, #### Resep 2, ...); 14.5 Monografi obat gaya MIMS (#### satu per obat)
- **15** Edukasi: 15.1 Yang dikatakan kepada pasien; 15.2 Terapi non-farmakologis
- **18** Rujuk: 18.1 Kriteria rujukan; 18.2 Contoh SBAR
- **19** Kasus: 19.1 Kasus 1; 19.2 Kasus 2; 19.3 Latihan roleplay dengan GPT (kalimat pembuka baku + prompt dalam blockquote)
- **20** Rujukan: daftar bullet (- ) dengan nama buku/artikel dicetak tebal
Bagian lain (1-7, 9-10, 12-13, 16-17) boleh punya subjudul khusus penyakit, tetapi judul 20 bagian tetap.
Urutan wajib di 14: obat -> prinsip pemilihan -> singkatan -> contoh resep -> monografi MIMS. Singkatan tidak boleh ditulis di tempat lain.
Cek dengan `python3 koas-kartu/_standar/lint.py koas-kartu/*.md` sebelum setiap PR.
