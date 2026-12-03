from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

FIGURES_DIR = Path(__file__).resolve().parents[1] / "figuras"
FIGURES_DIR.mkdir(exist_ok=True)

# Definición de P(h) con k = 80 L/(min*m)
def P(h):
    if 0 <= h < 0.5:
        return 0.0
    elif 0.5 <= h < 1.5:
        return 80.0 * (h - 0.5)
    elif 1.5 <= h < 3.0:
        return 80.0
    else:
        return np.nan

# Tramos para graficar suavemente
h_tramo1 = np.linspace(0.0, 0.5, 100)
p_tramo1 = np.zeros_like(h_tramo1)

h_tramo2 = np.linspace(0.5, 1.5, 200)
p_tramo2 = 80.0 * (h_tramo2 - 0.5)

h_tramo3 = np.linspace(1.5, 3.0, 200)
p_tramo3 = np.full_like(h_tramo3, 80.0)

fig, ax = plt.subplots(figsize=(8.8, 5.0), dpi=300)

# Trazado de los tres tramos
ax.plot(h_tramo1, p_tramo1, color="#1f4e78", linewidth=2.3, label=r"Caudal $P(h)$ ($\mathrm{L\cdot min^{-1}}$)")
ax.plot(h_tramo2, p_tramo2, color="#1f4e78", linewidth=2.3)
ax.plot(h_tramo3, p_tramo3, color="#1f4e78", linewidth=2.3)

# Puntos cerrados en empalmes y origen
puntos_cerrados_h = [0.0, 0.5, 1.5]
puntos_cerrados_p = [0.0, 0.0, 80.0]
ax.scatter(puntos_cerrados_h, puntos_cerrados_p, color="#1f4e78", s=45, zorder=5,
           label="Extremos incluidos (cerrados)")

# Punto abierto en h = 3 (excluido: 1.5 <= h < 3)
ax.scatter([3.0], [80.0], facecolors="white", edgecolors="#1f4e78", linewidths=2.0,
           s=55, zorder=6, label=r"Extremo $h = 3\text{ m}$ excluido (abierto)")

# Líneas guía punteadas en los umbrales
ax.axvline(0.5, color="#888888", linestyle="--", linewidth=1.0)
ax.axvline(1.5, color="#888888", linestyle="--", linewidth=1.0)
ax.axhline(80.0, color="#888888", linestyle=":", linewidth=1.0)

# Etiquetas de tramos y puntos clave
ax.text(0.25, 4.0, "Apagada", ha="center", va="bottom", fontsize=9, color="#222222")
ax.text(1.0, 44.0, "Modulación\n$80(h - 0.5)$", ha="center", va="center", fontsize=9, color="#222222")
ax.text(2.25, 83.0, "Caudal constante ($80$)", ha="center", va="bottom", fontsize=9, color="#222222")

ax.annotate("(0.5, 0)", xy=(0.5, 0), xytext=(10, 8), textcoords="offset points", fontsize=8.5)
ax.annotate("(1.5, 80)", xy=(1.5, 80), xytext=(-45, -16), textcoords="offset points", fontsize=8.5)
ax.annotate("(3, 80) abierto", xy=(3.0, 80), xytext=(-52, -18), textcoords="offset points", fontsize=8.5)

# Título, ejes y cuadrícula
ax.set_title(r"Caudal de la bomba $P(h)$ en función de la altura $h$", fontsize=12, fontweight="bold", pad=12)
ax.set_xlabel(r"Altura del agua $h$ ($\mathrm{m}$)", fontsize=10.5)
ax.set_ylabel(r"Caudal de la bomba $P(h)$ ($\mathrm{L\cdot min^{-1}}$)", fontsize=10.5)

ax.set_xlim(-0.08, 3.15)
ax.set_ylim(-5, 95)
ax.set_xticks(np.arange(0, 3.5, 0.5))
ax.set_yticks(np.arange(0, 100, 20))

ax.grid(True, linestyle="-", alpha=0.35)
ax.legend(loc="lower right", fontsize=8.5, frameon=True)

plt.tight_layout()
plt.savefig(FIGURES_DIR / "caudal_bomba_por_altura.png", dpi=300)
plt.show()
