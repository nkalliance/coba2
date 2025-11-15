def CoM(xs, ys, ms, n):
    xmTot = 0.0
    ymTot = 0.0
    mTot = 0.0
    for i in range(n):
        xmTot += xs[i] * ms[i]
        ymTot += ys[i] * ms[i]
        mTot += ms[i]
    return (xmTot / mTot, ymTot / mTot)

# Input jumlah segmen
n = int(input("Tentukan jumlah segmen: "))

# Inisialisasi array
x = [0.0 for _ in range(n)]
y = [0.0 for _ in range(n)]
m = [0.0 for _ in range(n)]

print("Jumlah segmen =", n)

# Input koordinat dan massa tiap segmen
for j in range(n):
    x[j] = float(input(f"Koordinat x segmen ke-{j+1}: "))
    y[j] = float(input(f"Koordinat y segmen ke-{j+1}: "))
    m[j] = float(input(f"Massa segmen ke-{j+1}: "))

# Hitung posisi pusat massa
xCom, yCom = CoM(x, y, m, n)

print(f"Posisi titik pusat massa: ({xCom:.2f}, {yCom:.2f})")
