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

# Create figure with subplots
fig = plt.figure(figsize=(16, 10))

# Subplot 1: Key metrics as text
ax1 = fig.add_subplot(2, 3, 1)
ax1.axis('off')
metrics = [
    "DESIGN METRICS",
    "",
    f"Exciton mass: 500× mₑ",
    f"Exciton density: 1×10³⁰ m⁻³",
    f"Plasmon enhancement: 12×",
    f"Trapping efficiency: 3×",
    "",
    "RESULTS",
    "",
    f"Screening: 564.6 eV",
    f"D-D threshold: 500 eV",
    f"Margin: 1.13×",
]
ax1.text(0.1, 0.9, '\n'.join(metrics), transform=ax1.transAxes, fontsize=12, verticalalignment='top', fontfamily='monospace')
ax1.set_title('Key Parameters', fontsize=14, fontweight='bold')

# Subplot 2: Screening bar
ax2 = fig.add_subplot(2, 3, 2)
materials = ['Our Design', 'D-D Threshold']
values = [564.6, 500]
colors = ['green', 'red']
bars = ax2.bar(materials, values, color=colors, alpha=0.7, edgecolor='black')
ax2.axhline(y=500, color='red', linestyle='--', alpha=0.5)
ax2.set_ylabel('Screening (eV)')
ax2.set_title('Threshold Comparison')
for bar, val in zip(bars, values):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10, f'{val} eV', ha='center')

# Subplot 3: Enhancement factor
ax3 = fig.add_subplot(2, 3, 3)
hybrid = TriplePentagonHybrid(exciton_density=1e30, plasmon_strength=12, exciton_mass=500)
U = hybrid.screening_potential()
hybrid_no_plasmon = TriplePentagonHybrid(exciton_density=1e30, plasmon_strength=1, exciton_mass=500)
U_no_plasmon = hybrid_no_plasmon.screening_potential()
hybrid_no_trap = TriplePentagonHybrid(exciton_density=1e30/3, plasmon_strength=12, exciton_mass=500)
U_no_trap = hybrid_no_trap.screening_potential()
categories = ['Base\n(no trap, no plasmon)', 'With\nplasmon only', 'With\ntrap only', 'Full\ndesign']
# Recompute properly
hybrid_base = TriplePentagonHybrid(exciton_density=1e30/3, plasmon_strength=1, exciton_mass=500)
U_base = hybrid_base.screening_potential()
hybrid_plasmon = TriplePentagonHybrid(exciton_density=1e30/3, plasmon_strength=12, exciton_mass=500)
U_plasmon = hybrid_plasmon.screening_potential()
hybrid_trap = TriplePentagonHybrid(exciton_density=1e30, plasmon_strength=1, exciton_mass=500)
U_trap = hybrid_trap.screening_potential()
values_corrected = [U_base, U_plasmon, U_trap, U]
bars = ax3.bar(categories, values_corrected, color='steelblue', alpha=0.7, edgecolor='black')
ax3.set_ylabel('Screening (eV)')
ax3.set_title('Contribution of Each Mechanism')
for bar, val in zip(bars, values_corrected):
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5, f'{val:.0f} eV', ha='center', fontsize=9)

# Subplot 4: Screening vs density (zoomed)
ax4 = fig.add_subplot(2, 3, 4)
densities = np.logspace(28, 31, 50)
U_vals = []
for n in densities:
    hybrid = TriplePentagonHybrid(exciton_density=n, plasmon_strength=12, exciton_mass=500)
    U_vals.append(hybrid.screening_potential())
ax4.semilogy(densities, U_vals, 'b-', linewidth=2)
ax4.axhline(y=500, color='r', linestyle='--', label='D-D threshold')
ax4.axvline(x=1e30, color='g', linestyle='--', label='Our density')
ax4.set_xlabel('Exciton Density (m⁻³)')
ax4.set_ylabel('Screening (eV)')
ax4.set_title('Screening vs Density (m=500×, p=12×)')
ax4.legend()
ax4.grid(True, alpha=0.3)
ax4.set_xscale('log')

# Subplot 5: Screening vs mass
ax5 = fig.add_subplot(2, 3, 5)
masses = np.linspace(100, 2000, 50)
U_vals = []
for m in masses:
    hybrid = TriplePentagonHybrid(exciton_density=1e30, plasmon_strength=12, exciton_mass=m)
    U_vals.append(hybrid.screening_potential())
ax5.plot(masses, U_vals, 'b-', linewidth=2)
ax5.axhline(y=500, color='r', linestyle='--', label='D-D threshold')
ax5.axvline(x=500, color='g', linestyle='--', label='Our mass')
ax5.set_xlabel('Exciton Mass (× mₑ)')
ax5.set_ylabel('Screening (eV)')
ax5.set_title('Screening vs Mass (n=1e30, p=12×)')
ax5.legend()
ax5.grid(True, alpha=0.3)

# Subplot 6: Schematic
ax6 = fig.add_subplot(2, 3, 6)
ax6.axis('off')
# Draw simple pentagon layers
for i, y in enumerate([0.7, 0.5, 0.3]):
    # Pentagon shape (simplified as circle for schematic)
    circle = plt.Circle((0.5, y), 0.08, color='blue' if i==1 else 'gray', alpha=0.5)
    ax6.add_patch(circle)
    ax6.text(0.5, y, f'Layer {3-i}', ha='center', va='center', fontsize=8)
# Arrows for graphene chains
ax6.annotate('', xy=(0.5, 0.62), xytext=(0.5, 0.58), arrowprops=dict(arrowstyle='<->', color='green'))
ax6.annotate('', xy=(0.5, 0.42), xytext=(0.5, 0.38), arrowprops=dict(arrowstyle='<->', color='green'))
# Labels
ax6.text(0.5, 0.85, 'Standing Plasmon Wave', ha='center', fontsize=10, fontweight='bold')
ax6.text(0.5, 0.15, 'Excitons in Quantum Dots', ha='center', fontsize=10, fontweight='bold')
ax6.text(0.5, 0.05, 'Graphene Chains (self-healing)', ha='center', fontsize=9, style='italic')
ax6.set_xlim(0, 1)
ax6.set_ylim(0, 1)
ax6.set_title('Schematic', fontsize=14, fontweight='bold')

plt.suptitle('Triple Pentagon Exciton-Plasmon Array for Low-Energy D-D Fusion', fontsize=18, fontweight='bold', y=0.98)
plt.tight_layout()
plt.savefig('dashboard_summary.png', dpi=300)
plt.savefig('dashboard_summary.pdf')
plt.show()