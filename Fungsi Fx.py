# Bilangan Bulat
x = int(input("Input Nilai x (Bilangan Bulat, Tidak Boleh 0): "))

# Cek Error x = 0 (15/x)
if x == 0:
    print("Error: Nomor 0 Terdeteksi.")
else:
    # Proses Perhitungan
    f = 2*(x**3) + 2*x + (15/x)
    
    # Hasil Proses
    print("\n=== HASIL PERHITUNGAN ===")
    print(f"Nilai x = {x}")
    print(f"f(x) = {f}")
