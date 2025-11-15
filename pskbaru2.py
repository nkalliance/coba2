import math

m_bola = 5.0      # kg
R_bola = 0.2      # m
m_palang = 0.5    # kg
L_palang = 2.0    # m

# Fungsi parallel axis theorem
def parallel_axis(Ic, m, d):
    return Ic + m * d**2

# Momen inersia bola terhadap pusatnya
I_bola_pusat = (2/5) * m_bola * R_bola**2

# Sumbu x → tegak lurus palang, lewat tengah palang
# Jarak tiap bola ke sumbu = 1 m
I_bola_x = 2 * parallel_axis(I_bola_pusat, m_bola, 1.0)
# Palang: batang tipis, sumbu tegak lurus batang lewat pusat
I_palang_x = (1/12) * m_palang * L_palang**2
I_total_x = I_bola_x + I_palang_x

# Sumbu y → sejajar palang, lewat pusat
# Bola: dianggap titik massa + momen inersia bola searah sumbu
I_bola_y = 2 * I_bola_pusat
# Palang: sumbu sejajar batang lewat pusat → I = 0
I_palang_y = 0
I_total_y = I_bola_y + I_palang_y


# Sumbu z → tegak lurus bidang (kayak keluar kertas), lewat tengah
# Sama kayak x (karena simetris)
I_bola_z = 2 * parallel_axis(I_bola_pusat, m_bola, 1.0)
I_palang_z = (1/12) * m_palang * L_palang**2
I_total_z = I_bola_z + I_palang_z

# Output
print(f"Ix = {I_total_x:.4f} kg.m^2")
print(f"Iy = {I_total_y:.4f} kg.m^2")
print(f"Iz = {I_total_z:.4f} kg.m^2")
