# Input
gaji_per_jam = float(input("Input Gaji/Jam (Rp): "))
jam_per_minggu = float(input("Input Jumlah Jam Kerja/Minggu: "))

# Lama kerja
minggu = 5

# 1. Pendapatan Sebelum Pajak
pendapatan_kotor = gaji_per_jam * jam_per_minggu * minggu

# 2. Pajak 14%
pajak = 0.14 * pendapatan_kotor
pendapatan_bersih = pendapatan_kotor - pajak

# 3. Pengeluaran Setelah Pajak
pakaian = 0.10 * pendapatan_bersih
alat_tulis = 0.01 * pendapatan_bersih

# Sisa Uang Setelah Beli Pakaian & Alat Tulis
sisa_uang = pendapatan_bersih - pakaian - alat_tulis

# 4. Sedekah 25% Dari Sisa Uang
sedekah = 0.25 * sisa_uang

# 5. Pembagian Sedekah
anak_yatim = 0.30 * sedekah
kaum_dhuafa = 0.70 * sedekah

# Output
print("\n=== HASIL PERHITUNGAN ===")
print(f"1. Pendapatan sebelum pajak        : Rp {pendapatan_kotor:,.2f}")
print(f"2. Pendapatan setelah pajak        : Rp {pendapatan_bersih:,.2f}")
print(f"3. Uang untuk pakaian & aksesoris  : Rp {pakaian:,.2f}")
print(f"4. Uang untuk alat tulis           : Rp {alat_tulis:,.2f}")
print(f"5. Uang yang disedekahkan          : Rp {sedekah:,.2f}")
print(f"6. Untuk anak yatim (30%)          : Rp {anak_yatim:,.2f}")
print(f"7. Untuk kaum dhuafa (70%)         : Rp {kaum_dhuafa:,.2f}")
