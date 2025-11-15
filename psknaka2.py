# diketahui
m_s = 5.0    # kg, tiap bola
R   = 0.2    # m, jari-jari bola
d   = 1.0    # m, jarak bula ke titik tengah (1/2 2 m)
m_r = 0.5    # kg, palang
L   = 2.0    # m, panjang palang

I_ball_center = 2/5 * m_s * R**2
Ix = 2 * I_ball_center #rodx abaykan
Iy = 2*(I_ball_center + m_s*d**2) + (1/12)*m_r*L**2
Iz = Iy

print(f"Ix = {Ix:.3f} kgm^2")
print(f"Iy = {Iy:.3f} kgm^2")
print(f"Iz = {Iz:.3f} kgm^2")
