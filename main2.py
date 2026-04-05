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

# Create grid
exciton_masses = np.linspace(100, 2000, 50)
exciton_densities = np.logspace(27, 31, 50)
X, Y = np.meshgrid(exciton_masses, exciton_densities)
Z = np.zeros_like(X)

for i in range(len(exciton_densities)):
    for j in range(len(exciton_masses)):
        hybrid = TriplePentagonHybrid(
            exciton_density=exciton_densities[i],
            plasmon_strength=12,
            exciton_mass=exciton_masses[j]
        )
        Z[i, j] = hybrid.screening_potential()

plt.figure(figsize=(12, 9))

# Contour plot
contour = plt.contourf(X, Y, Z, levels=[0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 2000, 5000], 
                        cmap='RdYlGn_r', extend='both')
plt.colorbar(contour, label='Screening Potential (eV)')

# Threshold contours
CS = plt.contour(X, Y, Z, levels=[500], colors='black', linewidths=2, linestyles='--')
plt.clabel(CS, inline=True, fontsize=12, fmt='D-D threshold (500 eV)')

CS2 = plt.contour(X, Y, Z, levels=[5000], colors='gray', linewidths=2, linestyles=':')
plt.clabel(CS2, inline=True, fontsize=12, fmt='D-T threshold (5000 eV)')

# Mark your winning point
plt.plot(500, 1e30, 'ro', markersize=15, label='Our design (500×, 1e30 m⁻³)')
plt.annotate('564.6 eV', xy=(500, 1e30), xytext=(800, 5e29),
             arrowprops=dict(arrowstyle='->', color='red'), fontsize=12, fontweight='bold')

plt.xlabel('Exciton Mass (× mₑ)', fontsize=14)
plt.ylabel('Exciton Density (m⁻³)', fontsize=14)
plt.title('Parameter Space: Screening Potential (Plasmon Enhancement = 12×)', fontsize=16)
plt.yscale('log')
plt.legend(loc='upper left')
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('figure2_parameter_heatmap.png', dpi=300)
plt.savefig('figure2_parameter_heatmap.pdf')
plt.show()