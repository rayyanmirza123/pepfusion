import numpy as np
import matplotlib.pyplot as plt

qe = 1.602e-19
m_e = 9.11e-31
eV_to_J = qe
keV_to_J = 1000 * eV_to_J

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
    
    def fusion_rate(self, E_keV, density_nuclei=1e28, velocity=1e6):
        U_eV = self.screening_potential()
        E_J = E_keV * keV_to_J
        U_J = U_eV * eV_to_J
        
        if U_J >= E_J:
            sigma = 1e-28
        else:
            # Gamow factor for D-D (approximate)
            G0 = 22.1 * np.sqrt(2/E_keV)  # Rough scaling
            G = G0 * np.sqrt(1 - U_J / E_J)
            P = np.exp(-G)
            sigma = 1e-28 * P
        
        rate = density_nuclei * velocity * sigma
        return rate

# Design configurations
configs = {
    'No screening': {'density': 0, 'plasmon': 1, 'mass': 1},
    'Perovskites': {'density': 5e27, 'plasmon': 8, 'mass': 400},
    'TMDC': {'density': 3e28, 'plasmon': 12, 'mass': 800},
    'Quantum Dots': {'density': 1e29, 'plasmon': 16, 'mass': 1500},
    'Our Design': {'density': 1e30, 'plasmon': 12, 'mass': 500}
}

energies = np.linspace(1, 20, 50)
plt.figure(figsize=(12, 8))

colors = ['gray', 'blue', 'green', 'orange', 'red']
linestyles = ['--', '-', '-', '-', '-']

for (name, params), color, ls in zip(configs.items(), colors, linestyles):
    if params['density'] == 0:
        # No screening case
        rates = []
        for E in energies:
            G0 = 22.1 * np.sqrt(2/E)
            P = np.exp(-G0)
            sigma = 1e-28 * P
            rate = 1e28 * 1e6 * sigma
            rates.append(rate)
    else:
        hybrid = TriplePentagonHybrid(
            exciton_density=params['density'],
            plasmon_strength=params['plasmon'],
            exciton_mass=params['mass']
        )
        rates = [hybrid.fusion_rate(E) for E in energies]
    
    plt.semilogy(energies, rates, color=color, linestyle=ls, linewidth=2, label=name)

# Net power threshold (very rough)
plt.axhline(y=1e14, color='black', linestyle=':', linewidth=2, label='Net power threshold (estimate)')

plt.xlabel('Center-of-Mass Energy (keV)', fontsize=14)
plt.ylabel('Fusion Rate (s⁻¹)', fontsize=14)
plt.title('Fusion Rate vs Energy for Different Material Platforms', fontsize=16)
plt.legend(loc='lower right', fontsize=10)
plt.grid(True, alpha=0.3)
plt.xlim(1, 20)
plt.ylim(1e-30, 1e20)

plt.tight_layout()
plt.savefig('figure4_fusion_rate_vs_energy.png', dpi=300)
plt.savefig('figure4_fusion_rate_vs_energy.pdf')
plt.show()