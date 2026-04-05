import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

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

# Create 3D grid
masses = np.linspace(100, 2000, 30)
densities = np.logspace(27, 31, 30)
M, D = np.meshgrid(masses, densities)
U_screen = np.zeros_like(M)

for i in range(len(densities)):
    for j in range(len(masses)):
        hybrid = TriplePentagonHybrid(
            exciton_density=densities[i],
            plasmon_strength=12,
            exciton_mass=masses[j]
        )
        U_screen[i, j] = hybrid.screening_potential()

# Create figure
fig = plt.figure(figsize=(14, 10))
ax = fig.add_subplot(111, projection='3d')

# Plot surface
surf = ax.plot_surface(M, np.log10(D), U_screen, cmap='viridis', alpha=0.8, edgecolor='none')

# Add threshold plane
dd_threshold = 500
x_range = np.array([100, 2000])
y_range = np.array([27, 31])
X_plane, Y_plane = np.meshgrid(x_range, y_range)
Z_plane = np.ones_like(X_plane) * dd_threshold
ax.plot_surface(X_plane, Y_plane, Z_plane, color='red', alpha=0.3, edgecolor='none')

# Mark winning point
win_x = 500
win_y = np.log10(1e30)
win_z = 564.6
ax.scatter(win_x, win_y, win_z, color='red', s=100, marker='o', label='Our design (564.6 eV)')

ax.set_xlabel('Exciton Mass (× mₑ)', fontsize=12)
ax.set_ylabel('log₁₀(Exciton Density)', fontsize=12)
ax.set_zlabel('Screening Potential (eV)', fontsize=12)
ax.set_title('3D Parameter Space: Screening vs Mass vs Density\n(Plasmon Enhancement = 12×)', fontsize=14)
ax.legend()

# Add colorbar
cbar = fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10)
cbar.set_label('Screening (eV)', fontsize=10)

plt.tight_layout()
plt.savefig('figure5_3d_parameter_space.png', dpi=300)
plt.savefig('figure5_3d_parameter_space.pdf')
plt.show()