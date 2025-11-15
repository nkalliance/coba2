# Anggota Kelompok 
# Nadya Naegri Swastika - 24/535574/PA/22721
# Dafinda Syakilla - 24/544479/PA/23129
# Salima Rodhiyatul Fitriyah - 24/539756/PA/22917


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("IoT_Fridge_NKD.csv")
values = data['fridge_temperature'].dropna().values  

N = len(values)
mean_val = np.mean(values)
std_pop = np.std(values, ddof=0)              
std_of_mean = std_pop / np.sqrt(N)           
prop_error = std_of_mean

def format_sigfig(x, sig=4):
    return f"{x:.{sig}g}"

print("\nHASIL PERHITUNGAN")
print("Jumlah data =", N)
print("Mean =", format_sigfig(mean_val))
print("Standar Deviasi Populasi =", format_sigfig(std_pop))
print("Standar Deviasi of Mean =", format_sigfig(std_of_mean))
print("Propagasi Error =", format_sigfig(prop_error))

plt.figure(figsize=(8,5))
plt.hist(values, bins=20, edgecolor='black', alpha=0.7)
plt.xlabel("Temperature (°C)")
plt.ylabel("Frekuensi")
plt.title("Histogram Data Fridge IoT")
plt.grid(alpha=0.3)
plt.show()
