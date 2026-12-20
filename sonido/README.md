# Biblioteca de sonido · Mente Cuántica

Todo viene de **Mixkit** (mixkit.co), con licencia gratuita para uso comercial sin atribución.

- `catalogo.json`: 25 pistas de música (5 ánimos: misteriosa, ambiental, electrónica, cinemática y suspenso) y 64 efectos (16 tipos).
  - La música NO se guarda en el repositorio: se descarga de su `url` al producir. `inicio_recomendado` es el segundo donde empieza el tramo más fuerte de la pista.
  - Los efectos sí están en `efectos/` (archivos pequeños).
- `elegir.py`: elige la pista que lleva más tiempo sin usarse y rota los efectos de cada tipo. Anota cada uso en `uso.json`.
- `construir_biblioteca.py`: vuelve a armar o ampliar la biblioteca.

## Reglas
1. Antes de sonorizar un video: `python3 sonido/elegir.py <video> [animo]` y usar lo que devuelve. **Nunca repetir la pista del video anterior.**
2. Ánimo según el contenido: misterio o revelación → misteriosa o suspenso; explicación tranquila → ambiental; ritmo y energía → electrónica; cierre épico → cinemática.
3. Mezcla (skill foco-dorado): música al menos 12 dB bajo la voz, con ducking y fundidos; una o dos pistas por video, con transición progresiva.
4. Nadie ha escuchado estos sonidos (se eligieron por categoría). Si Andrés rechaza uno, quitarlo de `catalogo.json` y anotarlo aquí.

## Sonidos rechazados por Andrés
(ninguno todavía)
