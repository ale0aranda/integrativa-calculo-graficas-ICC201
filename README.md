# Cálculo integral: modelos de captación de aguas lluvia

Proyecto académico con tres gráficas en Python para analizar modelos asociados a un sistema de captación y reutilización de aguas lluvia. Las gráficas corresponden a escenarios independientes: la evolución diaria del volumen no representa el llenado del estanque bajo el caudal de la bomba.

## Gráficas

1. **Calibración del sensor de nivel** — representa \(h(s)=\frac{3s}{s+1}\) para \(0\leq s\leq30\), con su asíntota de 3 m y la advertencia en \(h=2{,}8\) m.
   ![Calibración del sensor de nivel](figuras/calibracion_sensor_nivel.png)
2. **Caudal de la bomba según la altura** — muestra el caudal por tramos: apagada hasta 0,5 m, aumento progresivo hasta 80 L/min y luego caudal constante.
   ![Caudal de la bomba según la altura](figuras/caudal_bomba_por_altura.png)
3. **Evolución del volumen durante la jornada** — grafica \(V(t)=1000+120t^2-10t^3\) entre 0 y 12 h, junto con la capacidad nominal de 4000 L.
   ![Evolución del volumen durante la jornada](figuras/evolucion_volumen_jornada.png)

## Requisitos

- Python 3
- NumPy
- Matplotlib

Instala las dependencias con:

```bash
python -m pip install -r requirements.txt
```

## Generar las gráficas

Ejecuta cada script desde la raíz del proyecto:

```bash
python scripts/calibracion_sensor_nivel.py
python scripts/caudal_bomba_por_altura.py
python scripts/evolucion_volumen_jornada.py
```

Cada script guarda su imagen PNG en `figuras/` y abre la gráfica en pantalla.
