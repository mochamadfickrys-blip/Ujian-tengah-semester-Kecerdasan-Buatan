import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Definisi Variabel Fuzzy
permintaan = ctrl.Antecedent(np.arange(0, 1001, 1), 'permintaan')
persediaan = ctrl.Antecedent(np.arange(0, 501, 1), 'persediaan')
produksi = ctrl.Consequent(np.arange(0, 1001, 1), 'produksi')

# 2. Fungsi Keanggotaan untuk Permintaan
permintaan['sedikit'] = fuzz.trimf(permintaan.universe, [0, 0, 500])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [300, 500, 700])
permintaan['banyak'] = fuzz.trimf(permintaan.universe, [500, 1000, 1000])

# 3. Fungsi Keanggotaan untuk Persediaan
persediaan['sedikit'] = fuzz.trimf(persediaan.universe, [0, 0, 200])
persediaan['sedang'] = fuzz.trimf(persediaan.universe, [100, 250, 400])
persediaan['banyak'] = fuzz.trimf(persediaan.universe, [300, 500, 500])

# 4. Fungsi Keanggotaan untuk Produksi
produksi['berkurang'] = fuzz.trimf(produksi.universe, [0, 0, 500])
produksi['tambah'] = fuzz.trimf(produksi.universe, [300, 750, 1000])

# Visualisasi SEMUA fungsi keanggotaan dalam SATU figure
plt.figure(figsize=(15, 10))

# Subplot 1: Permintaan
plt.subplot(3, 1, 1)
for label, mf in permintaan.terms.items():
    plt.plot(permintaan.universe, mf.mf, label=label, linewidth=2)
plt.title('Fungsi Keanggotaan - PERMINTAAN', fontsize=14, fontweight='bold')
plt.xlabel('Jumlah Permintaan (unit)')
plt.ylabel('Derajat Keanggotaan')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xlim(0, 1000)

# Subplot 2: Persediaan
plt.subplot(3, 1, 2)
for label, mf in persediaan.terms.items():
    plt.plot(persediaan.universe, mf.mf, label=label, linewidth=2)
plt.title('Fungsi Keanggotaan - PERSEDIAAN', fontsize=14, fontweight='bold')
plt.xlabel('Jumlah Persediaan (unit)')
plt.ylabel('Derajat Keanggotaan')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xlim(0, 500)

# Subplot 3: Produksi
plt.subplot(3, 1, 3)
for label, mf in produksi.terms.items():
    plt.plot(produksi.universe, mf.mf, label=label, linewidth=2)
plt.title('Fungsi Keanggotaan - PRODUKSI', fontsize=14, fontweight='bold')
plt.xlabel('Jumlah Produksi (unit)')
plt.ylabel('Derajat Keanggotaan')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xlim(0, 1000)

plt.tight_layout()
plt.show()

# 5. Rule Base (Basis Aturan Fuzzy)
rule1 = ctrl.Rule(permintaan['banyak'] & persediaan['sedikit'], produksi['tambah'])
rule2 = ctrl.Rule(permintaan['banyak'] & persediaan['sedang'], produksi['tambah'])
rule3 = ctrl.Rule(permintaan['banyak'] & persediaan['banyak'], produksi['tambah'])
rule4 = ctrl.Rule(permintaan['sedang'] & persediaan['sedikit'], produksi['tambah'])
rule5 = ctrl.Rule(permintaan['sedang'] & persediaan['sedang'], produksi['berkurang'])
rule6 = ctrl.Rule(permintaan['sedang'] & persediaan['banyak'], produksi['berkurang'])
rule7 = ctrl.Rule(permintaan['sedikit'] & persediaan['sedikit'], produksi['berkurang'])
rule8 = ctrl.Rule(permintaan['sedikit'] & persediaan['sedang'], produksi['berkurang'])
rule9 = ctrl.Rule(permintaan['sedikit'] & persediaan['banyak'], produksi['berkurang'])

# 6. Sistem Kontrol Fuzzy
produksi_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9])
produksi_simulator = ctrl.ControlSystemSimulation(produksi_ctrl)

# 7. Contoh Perhitungan dan Visualisasi dalam Satu Figure
print("=== HASIL SIMULASI SISTEM FUZZY ===")

test_cases = [
    (800, 100, "Permintaan Tinggi, Persediaan Rendah"),
    (500, 400, "Permintaan Sedang, Persediaan Tinggi"),
    (200, 50, "Permintaan Rendah, Persediaan Rendah"),
    (900, 300, "Permintaan Sangat Tinggi, Persediaan Sedang")
]

# Visualisasi hasil untuk semua test case dalam satu figure
plt.figure(figsize=(16, 12))

for idx, (perm, pers, desc) in enumerate(test_cases, 1):
    produksi_simulator.input['permintaan'] = perm
    produksi_simulator.input['persediaan'] = pers
    produksi_simulator.compute()
    output = produksi_simulator.output['produksi']
    
    plt.subplot(2, 2, idx)
    
    # Plot fungsi keanggotaan produksi
    for label, mf in produksi.terms.items():
        plt.plot(produksi.universe, mf.mf, label=label, linewidth=2, alpha=0.7)
    
    # Tandai output produksi
    plt.axvline(x=output, color='red', linestyle='--', linewidth=3, 
                label=f'Produksi: {output:.1f} unit')
    
    plt.title(f'Kasus {idx}: {desc}\nPermintaan: {perm}, Persediaan: {pers}', 
              fontsize=12, fontweight='bold')
    plt.xlabel('Jumlah Produksi (unit)')
    plt.ylabel('Derajat Keanggotaan')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xlim(0, 1000)

plt.tight_layout()
plt.show()

# 8. Tampilkan hasil numerik
print("\n=== DETAIL HASIL PERHITUNGAN ===")
for perm, pers, desc in test_cases:
    produksi_simulator.input['permintaan'] = perm
    produksi_simulator.input['persediaan'] = pers
    produksi_simulator.compute()
    output = produksi_simulator.output['produksi']
    
    status = "TAMBAH PRODUKSI" if output > 500 else "KURANGI PRODUKSI"
    print(f"{desc}")
    print(f"  • Permintaan: {perm} unit")
    print(f"  • Persediaan: {pers} unit") 
    print(f"  • Produksi yang direkomendasikan: {output:.1f} unit")
    print(f"  • Keputusan: {status}")
    print()

# 9. Surface Plot (Tetap terpisah karena 3D)
def create_surface_plot():
    permintaan_range = np.arange(0, 1001, 50)
    persediaan_range = np.arange(0, 501, 25)
    
    x, y = np.meshgrid(permintaan_range, persediaan_range)
    z = np.zeros_like(x)
    
    for i in range(len(permintaan_range)):
        for j in range(len(persediaan_range)):
            produksi_simulator.input['permintaan'] = x[j, i]
            produksi_simulator.input['persediaan'] = y[j, i]
            produksi_simulator.compute()
            z[j, i] = produksi_simulator.output['produksi']
    
    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(x, y, z, cmap='viridis', alpha=0.8)
    ax.set_xlabel('Permintaan (unit)')
    ax.set_ylabel('Persediaan (unit)')
    ax.set_zlabel('Produksi (unit)')
    ax.set_title('Surface Plot 3D: Hubungan Permintaan, Persediaan, dan Produksi', 
                 fontsize=14, fontweight='bold')
    fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)
    plt.show()

create_surface_plot()

# 10. Fungsi rekomendasi praktis
def rekomendasi_produksi(permintaan_val, persediaan_val):
    produksi_simulator.input['permintaan'] = permintaan_val
    produksi_simulator.input['persediaan'] = persediaan_val
    produksi_simulator.compute()
    output = produksi_simulator.output['produksi']
    
    if output > 700:
        rekomendasi = "TINGKATKAN PRODUKSI SECARA SIGNIFIKAN"
        warna = "🟢"
    elif output > 500:
        rekomendasi = "TINGKATKAN PRODUKSI"
        warna = "🟡"
    elif output > 300:
        rekomendasi = "PERTAHANKAN PRODUKSI"
        warna = "🟠"
    else:
        rekomendasi = "KURANGI PRODUKSI"
        warna = "🔴"
    
    return output, rekomendasi, warna

# Tampilkan rekomendasi akhir
print("=== REKOMENDASI PRODUKSI FINAL ===")
final_test = [(850, 80), (550, 350), (300, 200), (150, 400), (950, 100)]
for perm, pers in final_test:
    output, rekom, warna = rekomendasi_produksi(perm, pers)
    print(f"{warna} Permintaan: {perm:3d}, Persediaan: {pers:3d} → Produksi: {output:6.1f} → {rekom}")