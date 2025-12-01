# Analisis Data Penjualan & Stok Komoditas TTIC

**Anggota:**  
1. <Wisnu saputra – 231011400761 >  
2. <Ragil Fadhilah Akhdan – 231011400785>  
3. <Muhammad Ilham – 231011400815>  
4. <Muhammad Fahmi – 231011400772>  
5. <Muhamad Khaerullah – 231011401601>  
6. <Bimo Tri Nugroho – 231011402859>  

... (maks 7 orang)

## Deskripsi
Analisis data penjualan dan stok komoditas pada Toko Tani Indonesia Center (TTIC) menggunakan dua metode:
1. Metode 1 — Manual / Semi-otomatis di Excel  
2. Metode 2 — Komputerisasi dengan Python (dengan visualisasi)

## Dataset
Nama dataset: Data Penjualan dan Stok Komoditas TTIC (per 13 Mei 2020)  
Sumber: https://data.kalbarprov.go.id/en_AU/dataset/data-penjualan-dan-stok-komoditas-di-toko-tani-indonesia-center-ttic-per-13-mei-2020/resource/f792b86d-41ab-4faf-97cf-f1dd877ee05a

File dataset bersih: `dataset/data_ttci_clean.csv`

## Struktur Repo
```
/ (root)
├─ README.md
├─ dataset/
│  └─ data_ttci_clean.csv
├─ excel/
│  └─ data_clean.xlsx
├─ python/
│  ├─ analysis.py
│  ├─ analysis.ipynb
│  └─ outputs/
│     ├─ volume_chart.png (di-generate saat menjalankan script)
│     └─ omzet_chart.png (di-generate saat menjalankan script)
└─ docs/
```

## Cara menjalankan (Python)
1. Pastikan python 3.x terpasang.  
2. (Opsional) buat virtualenv, lalu install:  
```
pip install pandas matplotlib
```
3. Jalankan script:
```
cd python
python analysis.py
```
Grafik akan tersimpan di `python/outputs/`.

## Metode 1 — Excel
Buka `excel/data_clean.xlsx`. Tambahkan rumus:
- `TOTAL OMZET = VOLUME * HARGA`
- Klasifikasi stok: `=IF(VOLUME<20,"KRITIS",IF(VOLUME<100,"MENIPIS","AMAN"))`

## 🔍 Deskripsi Metode Analisis

Proyek ini menganalisis data penjualan dan stok komoditas TTIC menggunakan algoritma sederhana untuk klasifikasi stok dan visualisasi kinerja penjualan.

### Metode 1: Manual / Semi-otomatis (Excel)

Metode ini dilakukan pada file `excel/data_clean.xlsx` dengan menambahkan dua perhitungan utama:

1.  **Perhitungan Omzet:** Menghitung total omzet penjualan dengan rumus sederhana: `Omzet = Volume x Harga`.
2.  **Klasifikasi Stok:** Menentukan status ketersediaan komoditas berdasarkan kolom `VOLUME` menggunakan fungsi logika IF (Conditional Logic) dengan kriteria:
    * **KRITIS:** Jika Volume < 20
    * **MENIPIS:** Jika Volume < 100
    * **AMAN:** Jika Volume >= 100

### Metode 2: Komputerisasi (Python)

Metode ini menggunakan bahasa pemrograman **Python** dengan *library* **Pandas** untuk pembersihan data, dan **Matplotlib** untuk visualisasi. Logika pembersihan data (menghapus baris total dan mengisi data hilang) diimplementasikan secara otomatis. Hasil utamanya adalah visualisasi untuk membandingkan performa setiap komoditas.



