def CoM(xs, ys, ms, n):
    xmTot = 0.0
    ymTot = 0.0
    mTot = 0.0
    for i in range(n):
        xmTot += xs[i] * ms[i]
        ymTot += ys[i] * ms[i]
        mTot += ms[i]
    return (xmTot / mTot, ymTot / mTot)

# Jumlah segmen (kepala + gagang)
n = 2  

# Centroid tiap segmen (hasil hitungan poligon sebelumnya)
# Kepala palu: (28.00, 66.42)
# Gagang palu: (27.08, 24.01)
xs = [28.00, 27.08]
ys = [66.42, 24.01]

# Massa tiap segmen
ms = [10.0, 0.5]

# Hitung pusat massa total
xCom, yCom = CoM(xs, ys, ms, n)

print(f"Posisi titik pusat massa: ({xCom:.2f}, {yCom:.2f})")
