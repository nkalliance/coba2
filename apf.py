import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# 1. Load data dari CSV
# ----------------------------
# Pastikan file CSV ada di folder yang sama dengan script ini
data = pd.read_csv("IoT_Fridge_NKD.csv")

# Ganti 'temperature' sesuai dengan nama kolom yang ada di CSV
values = data['fridge_temperature'].dropna().values  

# ----------------------------
# 2. Hitung statistik dasar
# ----------------------------
N = len(values)
mean_val = np.mean(values)
std_pop = np.std(values, ddof=0)              # standar deviasi populasi
std_of_mean = std_pop / np.sqrt(N)           # standar deviasi of mean

# ----------------------------
# 3. Propagasi error
# ----------------------------
# Jika hanya 1 variabel, propagasi error = std_of_mean
prop_error = std_of_mean

# ----------------------------
# 4. Format angka penting
# ----------------------------
def format_sigfig(x, sig=4):
    """Format angka ke jumlah significant figures tertentu"""
    return f"{x:.{sig}g}"

print("\n=== HASIL PERHITUNGAN ===")
print("Jumlah data =", N)
print("Mean =", format_sigfig(mean_val))
print("Standar Deviasi Populasi =", format_sigfig(std_pop))
print("Standar Deviasi of Mean =", format_sigfig(std_of_mean))
print("Propagasi Error =", format_sigfig(prop_error))

# ----------------------------
# 5. Histogram
# ----------------------------
plt.figure(figsize=(8,5))
plt.hist(values, bins=20, edgecolor='black', alpha=0.7)
plt.xlabel("Temperature (°C)")
plt.ylabel("Frekuensi")
plt.title("Histogram Data Fridge IoT")
plt.grid(alpha=0.3)
plt.show()
