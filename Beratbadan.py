# Tinggi Badan (Meter)
tinggi = float(input("Masukkan Tinggi Badan (Meter): "))

# Input BMI yang diharapkan
bmi = float(input("Masukkan BMI yang diharapkan: "))

# Menghitung berat badan yang diperlukan
berat = bmi * (tinggi ** 2)

# Menampilkan hasil
print("\n=== HASIL PERHITUNGAN ===")
print(f"Tinggi badan        : {tinggi} Meter")
print(f"BMI yang diharapkan : {bmi}")
print(f"Berat badan ideal   : {berat:.2f} kg")