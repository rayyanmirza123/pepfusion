import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Constants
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

# Generate data
exciton_masses = [100, 200, 500, 1000, 1500, 2000]
exciton_densities = np.logspace(26, 31, 50)
plasmon_factors = [4, 8, 12, 16]

plt.figure(figsize=(12, 8))

colors = ['blue', 'green', 'orange', 'red']
for p, color in zip(plasmon_factors, colors):
    U_vals = []
    for n in exciton_densities:
        hybrid = TriplePentagonHybrid(exciton_density=n, plasmon_strength=p, exciton_mass=500)
        U_vals.append(hybrid.screening_potential())
    plt.semilogy(exciton_densities, U_vals, color=color, linewidth=2, label=f'Plasmon enhancement = {p}×')

# Threshold lines
plt.axhline(y=500, color='black', linestyle='--', linewidth=2, label='D-D threshold (500 eV)')
plt.axhline(y=5000, color='gray', linestyle=':', linewidth=2, label='D-T threshold (5000 eV)')

# Mark your winning point
winning_point = (1e30, 564.6)
plt.plot(winning_point[0], winning_point[1], 'ro', markersize=12, label='Our design (564.6 eV)')
plt.annotate(f'564.6 eV\nn=1e30 m⁻³, p=12×, m=500×', 
             xy=winning_point, xytext=(winning_point[0]*1.5, winning_point[1]*1.5),
             arrowprops=dict(arrowstyle='->', color='red'), fontsize=10)

plt.xlabel('Exciton Density (m⁻³)', fontsize=14)
plt.ylabel('Screening Potential (eV)', fontsize=14)
plt.title('Triple Pentagon Exciton-Plasmon Array: Screening vs Exciton Density', fontsize=16)
plt.legend(loc='lower right', fontsize=10)
plt.grid(True, alpha=0.3)
plt.xscale('log')
plt.ylim(1, 10000)

plt.tight_layout()
plt.savefig('figure1_screening_vs_density.png', dpi=300)
plt.savefig('figure1_screening_vs_density.pdf')
plt.show()