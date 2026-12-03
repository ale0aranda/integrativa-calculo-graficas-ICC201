from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

FIGURES_DIR = Path(__file__).resolve().parents[1] / "figuras"
FIGURES_DIR.mkdir(exist_ok=True)

# 1. Dominio y modelo del sensor
s = np.linspace(0, 30, 500)
h = (3 * s) / (s + 1)

# 2. Puntos de referencia (s, h(s)) según la Tarea 1
puntos_s = [0, 0.2, 1, 5, 15, 29, 30]
puntos_h = [(3 * x) / (x + 1) for x in puntos_s]

# Umbral de advertencia: h = 2.8 m -> s = 14
s_umbral = 14
h_umbral = 2.8

# 3. Configuración de la figura
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=300)

# Curva principal y asíntota horizontal
ax.plot(s, h, color="#1f4e78", linewidth=2.2, label=r"Modelo $h(s) = \frac{3s}{s+1}$")
ax.axhline(3.0, color="#c00000", linestyle="--", linewidth=1.4, label=r"Asíntota horizontal $h = 3\text{ m}$")

# Puntos de referencia
ax.scatter(puntos_s, puntos_h, color="#1f4e78", s=36, zorder=4, label="Puntos de referencia")

# Marcador destacado para el umbral (14, 2.8)
ax.scatter([s_umbral], [h_umbral], color="#e67e22", marker="s", s=70, zorder=5,
           label=r"Umbral de advertencia $(14,\, 2.8\text{ m})$")

# Líneas guía suaves hasta el umbral
ax.plot([s_umbral, s_umbral], [0, h_umbral], color="#e67e22", linestyle=":", linewidth=1.1)
ax.plot([0, s_umbral], [h_umbral, h_umbral], color="#e67e22", linestyle=":", linewidth=1.1)

# Etiquetas de puntos clave (evitando encimarse)
anotaciones = [
    (0, 0, (8, 8)),
    (0.2, 0.5, (10, -4)),
    (1, 1.5, (8, -10)),
    (5, 2.5, (-10, -16)),
    (14, 2.8, (-18, 10)),
    (29, 2.9, (-38, -16)),
]
for x_val, y_val, offset in anotaciones:
    ax.annotate(
        f"({x_val:g}, {y_val:g})",
        xy=(x_val, y_val),
        xytext=offset,
        textcoords="offset points",
        fontsize=8.5,
        color="#222222"
    )

# 4. Título, ejes, límites y cuadrícula
ax.set_title(r"Calibración del sensor de nivel para $0 \leq s \leq 30$", fontsize=12, fontweight="bold", pad=12)
ax.set_xlabel("Señal normalizada $s$ (adimensional)", fontsize=10.5)
ax.set_ylabel("Altura estimada $h(s)$ (m)", fontsize=10.5)

ax.set_xlim(0, 30.5)
ax.set_ylim(0, 3.35)
ax.set_xticks(np.arange(0, 31, 2))
ax.set_yticks(np.arange(0, 3.5, 0.5))

ax.grid(True, linestyle="-", alpha=0.35)
ax.legend(loc="lower right", fontsize=9, frameon=True)

plt.tight_layout()

# Guardar imagen nítida para insertar en Word
plt.savefig(FIGURES_DIR / "calibracion_sensor_nivel.png", dpi=300)
plt.show()
