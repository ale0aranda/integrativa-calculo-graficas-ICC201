from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

FIGURES_DIR = Path(__file__).resolve().parents[1] / "figuras"
FIGURES_DIR.mkdir(exist_ok=True)


# Modelo de volumen en la jornada: V(t) = 1000 + 120*t^2 - 10*t^3 (L), 0 <= t <= 12 (h)
def V(t):
    return 1000.0 + 120.0 * (t**2) - 10.0 * (t**3)


t = np.linspace(0, 12, 500)
v_vals = V(t)

# Puntos clave del análisis
t_inflexion, v_inflexion = 4.0, V(4.0)  # (4, 2280)
t_maximo, v_maximo = 8.0, V(8.0)  # (8, 3560)
t_ini, v_ini = 0.0, V(0.0)  # (0, 1000)
t_fin, v_fin = 12.0, V(12.0)  # (12, 1000)

fig, ax = plt.subplots(figsize=(9.0, 5.2), dpi=300)

# Curva V(t) y línea de capacidad nominal 4000 L
ax.plot(
    t,
    v_vals,
    color="#1f4e78",
    linewidth=2.3,
    label=r"Volumen $V(t) = 1000 + 120t^2 - 10t^3$ ($\mathrm{L}$)",
)
ax.axhline(
    4000.0,
    color="#c00000",
    linestyle="--",
    linewidth=1.4,
    label=r"Capacidad nominal ($4000\text{ L}$)",
)

# Puntos destacados: inflexión y máximo absoluto
ax.scatter(
    [t_inflexion],
    [v_inflexion],
    color="#e67e22",
    s=55,
    zorder=5,
    label=r"Punto de inflexión $(4\text{ h},\, 2280\text{ L})$",
)
ax.scatter(
    [t_maximo],
    [v_maximo],
    color="#1e8449",
    s=65,
    zorder=6,
    label=r"Máximo absoluto $(8\text{ h},\, 3560\text{ L})$",
)
ax.scatter([t_ini, t_fin], [v_ini, v_fin], color="#1f4e78", s=40, zorder=4)

# Líneas guía punteadas
ax.plot(
    [t_inflexion, t_inflexion],
    [0, v_inflexion],
    color="#e67e22",
    linestyle=":",
    linewidth=1.0,
)
ax.plot(
    [0, t_inflexion],
    [v_inflexion, v_inflexion],
    color="#e67e22",
    linestyle=":",
    linewidth=1.0,
)

ax.plot(
    [t_maximo, t_maximo], [0, v_maximo], color="#1e8449", linestyle=":", linewidth=1.0
)
ax.plot(
    [0, t_maximo], [v_maximo, v_maximo], color="#1e8449", linestyle=":", linewidth=1.0
)

# Etiquetas de zonas y puntos
ax.annotate(
    "Inflexión\n(4 h, 2280 L)",
    xy=(4, 2280),
    xytext=(-58, 12),
    textcoords="offset points",
    fontsize=8.5,
    color="#222222",
)
ax.annotate(
    "Máximo\n(8 h, 3560 L)",
    xy=(8, 3560),
    xytext=(-52, 12),
    textcoords="offset points",
    fontsize=8.5,
    color="#222222",
)
ax.annotate(
    "(0 h, 1000 L)",
    xy=(0, 1000),
    xytext=(8, -14),
    textcoords="offset points",
    fontsize=8.5,
    color="#222222",
)
ax.annotate(
    "(12 h, 1000 L)",
    xy=(12, 1000),
    xytext=(-58, 10),
    textcoords="offset points",
    fontsize=8.5,
    color="#222222",
)

ax.text(
    2.0,
    1450,
    "Crece y acelera\n($V'>0, V''>0$)",
    ha="center",
    va="center",
    fontsize=8.2,
    color="#444444",
)
ax.text(
    6.1,
    3260,
    "Crece y desacelera\n($V'>0, V''<0$)",
    ha="center",
    va="center",
    fontsize=8.2,
    color="#444444",
)
ax.text(
    10.3,
    2100,
    "Decrece\n($V'<0$)",
    ha="center",
    va="center",
    fontsize=8.5,
    color="#444444",
)

# Título, ejes, escala y cuadrícula
ax.set_title(
    r"Evolución del volumen $V(t)$ durante la jornada ($0 \leq t \leq 12\text{ h}$)",
    fontsize=12,
    fontweight="bold",
    pad=12,
)
ax.set_xlabel(r"Tiempo $t$ ($\mathrm{h}$)", fontsize=10.5)
ax.set_ylabel(r"Volumen almacenado $V(t)$ ($\mathrm{L}$)", fontsize=10.5)

ax.set_xlim(0, 12.4)
ax.set_ylim(0, 4400)
ax.set_xticks(np.arange(0, 13, 2))
ax.set_yticks(np.arange(0, 4501, 1000))

ax.grid(True, linestyle="-", alpha=0.35)
ax.legend(loc="upper left", fontsize=8.2, frameon=True)

plt.tight_layout()
plt.savefig(FIGURES_DIR / "evolucion_volumen_jornada.png", dpi=300)
plt.show()
