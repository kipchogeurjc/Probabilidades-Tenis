 
# Probabilidades-Tenis

Este proyecto simula partidos de tenis, bádminton y ping pong para analizar cómo la probabilidad de ganar un punto influye en el porcentaje de partidos ganados por un jugador.

## ¿Qué se busca lograr?

El objetivo es comparar cómo las reglas de cada deporte afectan la probabilidad de que un jugador gane el partido, dado que tiene una probabilidad fija de ganar cada punto. Se realiza un barrido de probabilidades (de 0.40 a 0.60) y se simulan 10000 partidos para cada deporte, mostrando el porcentaje de victorias para el Jugador 1.


La gráfica generada ilustra la relación entre la probabilidad de ganar un punto y el porcentaje de partidos ganados en cada deporte:

![Resultados de la simulación](grafica_resultados.png)

## Análisis de los resultados

Se observa que, aunque la probabilidad de ganar un punto es la misma para todos los deportes, el porcentaje de partidos ganados varía según las reglas de cada uno. El tenis tiende a favorecer más al jugador con mayor probabilidad, mostrando una curva más pronunciada, mientras que el ping pong y el bádminton presentan una transición más suave. Esto refleja cómo la estructura de sets y juegos puede amplificar o suavizar las diferencias de habilidad entre los jugadores.

## Requisitos

Instala las dependencias necesarias ejecutando:

```bash
pip install -r requirements.txt
```

## Cómo ejecutar

Ejecuta el script `probabilidad_tenis.py` para generar la simulación y la gráfica. La imagen se guarda automáticamente como `grafica_resultados.png` en el mismo directorio.

## Detalles de la simulación
- **Tenis**: Mejor de 5 sets, con reglas de juego y tiebreak.
- **Bádminton**: Mejor de 3 juegos, con reglas de puntos y límite de 30.
- **Ping Pong**: Mejor de 5 juegos, con reglas de puntos.

Puedes modificar la probabilidad inicial o el número de simulaciones para experimentar con diferentes escenarios.

## La paradoja: ganar un partido perdiendo más puntos

Descripción breve:

En algunos deportes de raqueta (y en particular en tenis) es posible ganar el partido aunque en el total de puntos el ganador haya anotado menos que el perdedor. Esto ocurre porque la competición tiene una estructura jerárquica (puntos → juegos → sets → partido) y además hay "puntos decisivos": momentos en los que un solo punto puede cerrar un juego o un set. Si un jugador es especialmente efectivo en esos puntos decisivos pero menos efectivo en puntos "normales", puede ganar los momentos clave y por tanto el partido, aun acumulando menos puntos en total.

(por revisar código y resultados)