# Cálculo integral: modelos de captación de aguas lluvia

Proyecto académico con tres gráficas en Python para analizar modelos asociados a un sistema de captación y reutilización de aguas lluvia. Las gráficas corresponden a escenarios independientes: la evolución diaria del volumen no representa el llenado del estanque bajo el caudal de la bomba.

## Gráficas

### Calibración del sensor de nivel

La altura estimada depende de la señal normalizada $s$, para $0\leq s\leq 30$. La curva se aproxima a una asíntota de 3 m y señala el umbral de advertencia de 2,8 m.

$$
h(s)=\frac{3s}{s+1}
$$

![Gráfica de calibración del sensor de nivel](figuras/calibracion_sensor_nivel.png)

### Caudal de la bomba según la altura

El caudal $P(h)$ se apaga por debajo de 0,5 m, aumenta linealmente hasta 80 L/min y luego permanece constante.

$$
P(h)=
\begin{cases}
0, & 0\leq h<0{,}5,\\
80\,(h-0{,}5), & 0{,}5\leq h<1{,}5,\\
80, & 1{,}5\leq h<3.
\end{cases}
$$

![Gráfica del caudal de la bomba según la altura](figuras/caudal_bomba_por_altura.png)

### Evolución del volumen durante la jornada

El volumen $V(t)$ se modela entre 0 y 12 horas. Esta evolución es un escenario independiente del caudal de la bomba; también se muestra la capacidad nominal de 4000 L.

$$
V(t)=1000+120t^2-10t^3,\qquad 0\leq t\leq 12
$$

![Gráfica de la evolución del volumen durante la jornada](figuras/evolucion_volumen_jornada.png)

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
