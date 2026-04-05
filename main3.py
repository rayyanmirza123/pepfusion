import numpy as np
import matplotlib.pyplot as plt

m_e = 9.11e-31

class TriplePentagonHybrid:
    def __init__(self, exciton_density=1e28, plasmon_strength=4.0, exciton_mass=500):
        self.n_exciton = exciton_density
        self.plasmon_enhancement = plasmon_strength
        self.m_exciton = exciton_mass * m_e
        self.trapping_efficiency = 3.0
        self.n_effective = self.n_exciton * self.trapping_efficiency * self.plasmon_enhancement
    
    def screening_potential(self):
        n_ref = 1e29
        m_ref = m_e
        U_ref = 10
        U = U_ref * ((self.n_effective * self.m_exciton) / (n_ref * m_ref))**(1/3)
        return U

# Material parameters
materials = {
    'Perovskites': {'mass': 400, 'density': 5e27, 'plasmon': 8},
    'TMDC (MoS₂)': {'mass': 800, 'density': 3e28, 'plasmon': 12},
    'Quantum Dots': {'mass': 1500, 'density': 1e29, 'plasmon': 16},
    'Quantum Dot\nArrays (Our Design)': {'mass': 500, 'density': 1e30, 'plasmon': 12}
}

# Calculate screening
screening_vals = []
material_names = []

for name, params in materials.items():
    hybrid = TriplePentagonHybrid(
        exciton_density=params['density'],
        plasmon_strength=params['plasmon'],
        exciton_mass=params['mass']
    )
    U = hybrid.screening_potential()
    screening_vals.append(U)
    material_names.append(name)

# Threshold
dd_threshold = 500
dt_threshold = 5000

plt.figure(figsize=(12, 7))

# Create bars
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
bars = plt.bar(material_names, screening_vals, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar, val in zip(bars, screening_vals):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
             f'{val:.0f} eV', ha='center', va='bottom', fontsize=11, fontweight='bold')

# Threshold lines
plt.axhline(y=dd_threshold, color='red', linestyle='--', linewidth=2, label=f'D-D Threshold (500 eV)')
plt.axhline(y=dt_threshold, color='gray', linestyle=':', linewidth=2, label=f'D-T Threshold (5000 eV)')

# Highlight which design exceeds threshold
if max(screening_vals) >= dd_threshold:
    plt.fill_between([-0.5, 3.5], dd_threshold, max(screening_vals) + 50, 
                     alpha=0.1, color='green', label='Above D-D Threshold')

plt.ylabel('Screening Potential (eV)', fontsize=14)
plt.title('Screening Performance by Material Platform\n(Triple Pentagon + Excitons + Plasmons)', fontsize=16)
plt.legend(loc='upper left', fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.ylim(0, max(screening_vals) * 1.2)

plt.tight_layout()
plt.savefig('figure3_material_comparison.png', dpi=300)
plt.savefig('figure3_material_comparison.pdf')
plt.show()