import pandas as pd
import matplotlib.pyplot as plt
import os 


output_dir = 'outputs'
# Cek apakah folder 'outputs' sudah ada
if not os.path.exists(output_dir):
    # Jika belum ada, buat foldernya
    os.makedirs(output_dir)


df = pd.read_csv('../dataset/data_ttci_clean.csv')


df = df[df['NAMA BARANG'] != 'JUMLAH TOTAL']


df[['VOLUME', 'HARGA', 'OMZET']] = df[['VOLUME', 'HARGA', 'OMZET']].fillna(0)



plt.figure(figsize=(10, 4))
plt.bar(df['NAMA BARANG'], df['VOLUME'])
plt.xticks(rotation=90)
plt.title('Volume Penjualan per Komoditas')
plt.tight_layout()

plt.savefig(f'{output_dir}/volume_chart.png')
plt.close() 

plt.figure(figsize=(10, 4))
plt.bar(df['NAMA BARANG'], df['OMZET'])
plt.xticks(rotation=90)
plt.title('Omzet per Komoditas')
plt.tight_layout()

plt.savefig(f'{output_dir}/omzet_chart.png')
plt.close()

print("Script berhasil dijalankan. Grafik tersimpan di python/outputs/")