# Estructura de miniaturas de YouTube · Mente Cuántica

Las hace el agente **Miniaturista**, siempre en estilo Foco Dorado (`.claude/skills/foco-dorado/SKILL.md`).

## Formato
- 1280×720 PNG (16:9), menos de 2 MB. Para Shorts, además, una vertical de 1080×1920.
- Tiene que leerse en pequeño: revisarla reducida a 168×94 px (el tamaño del celular). Si no se entiende ahí, no sirve.

## Estructura (siempre)
1. **Un solo protagonista** grande (40–50 % del ancho): una silueta con borde de luz dorado, a la derecha o al centro. Que muestre una emoción o una acción clara (sorpresa, mirar hacia la luz, señalar).
2. **Una sola luz fuerte**: reflector, puerta o halo dorado detrás o sobre el protagonista. Todo lo demás en sombra.
3. **Texto de 2 a 4 palabras**, a la izquierda, enorme (ocupa unos 40 % de la altura), en Space Grotesk Bold, con una palabra en dorado y brillo. **El texto NO repite el título:** lo completa y abre una pregunta. Ejemplo: título "Tu cerebro SÍ puede manifestar" → miniatura "NO LO VES".
4. **Un objeto de curiosidad** pequeño que genere pregunta (el gorila asomando, una puerta entreabierta, una flecha de luz hacia algo oculto).
5. **Contraste máximo**: fondo oscuro violeta, el sujeto y el texto como lo más brillante. Nada de detalles pequeños ni más de 3 elementos.
6. **Marca constante**: un pequeño "MC" o el mismo encuadre de luz en todas, para que el canal se reconozca en la página.

## Lecciones del video de referencia (Argo, «Cómo monetizar un canal faceless en 7 días»), enviado por Andrés el 2026-12-20
- **Prueba de 1 segundo:** en el celular la miniatura es del tamaño de un sello y se decide en 1 s. Tapa el título: si no se entiende de qué va el video, la miniatura falla. Sin el título no debe ser solo "un dibujo bonito".
- **Una sola cosa en la imagen: lo que PASA en el video** (la escena clave), no un símbolo genérico.
- **Máximo 3 palabras**, que digan lo que el título no dice (esta regla reemplaza el "2 a 4" de arriba).
- Miniatura primero, título después. El título copia la **estructura** (no las palabras) de los videos con más visitas del nicho.
- Medir en YouTube Studio: si el **CTR está por debajo del 6 %**, fallan la miniatura o el título. En el ejemplo, pasar de 1,9 % a 9,4 % se logró solo con esto.
- Antes de diseñar: revisar las miniaturas de los videos más vistos del nicho sobre el mismo tema y proponerle a Andrés cómo se haría, antes de dibujar.

## Cómo ver miniaturas de referencia (sin Gemini)
- Buscar el video: `curl` a `https://www.youtube.com/results?search_query=...` con User-Agent de navegador y leer `ytInitialData` (trae ID, título, canal y vistas).
- Descargar la miniatura: `https://i.ytimg.com/vi/ID/maxresdefault.jpg` (host habilitado en el entorno el 2026-12-20) y verla con Read.
- La página del video y los subtítulos sí piden verificación anti-bot: para transcribir hace falta Gemini o que Andrés pegue la transcripción.

## Referente del video 01: Laín, «Manifiesta en segundos. No estoy bromeando…» (ID 9lmyqQQ5ax8, 64K)
Imagen en `miniaturas/referencias/lain-manifiesta-en-segundos.jpg` (solo referencia de diagramación, no se copia ni se publica). Cuadrícula 3×3:
- **Fila de arriba, todo el ancho:** cinta roja con señal de advertencia amarilla y el texto «¡NO ABUSES DE ESTO!» (4 palabras, una línea, blanco-crema, ~15 % del alto). No repite el título.
- **Centro (medio y abajo):** la persona, de frente, mirando a cámara, con las dos manos abiertas hacia el espectador (gesto de "alto").
- **Izquierda:** figura meditando con chakras y destello de colores (lo místico).
- **Derecha:** billetes y rosas (el deseo), con una flecha roja curva que baja desde la cinta y los señala.
- **Fondo:** cielo estrellado oscuro. Tres elementos + cinta, colores muy saturados.
- **Fórmula:** advertencia + «ESTO» sin decir qué es + flecha hacia el objeto de deseo.

## Correcciones de Andrés (2026-12-20)
- **El texto de la miniatura SIEMPRE es un titular llamativo y contraintuitivo**: algo que contradiga lo que la persona cree y la obligue a mirar (ej.: «TUS OJOS MIENTEN»). Nunca una frase neutra o descriptiva.
- **La imagen debe ser explícita y fácil de entender.** Las siluetas negras abstractas no se entienden: el objeto clave (ej. el gorila) se dibuja reconocible, con cara y cuerpo, iluminado de lleno. Pocos elementos (2 como máximo además del texto).
- **El titular sale del corazón del video, no es genérico.** Primero resumir el video y decir por qué es fuerte (la promesa o el descubrimiento); justo eso va en el titular, conectado con lo que la audiencia desea. Mal: «EL 50 % NO LO VE» (no se entiende). Bien: «EL 50 % NO SABE CÓMO MANIFESTAR SU REALIDAD». Por eso el texto puede tener de 4 a 8 palabras si hace falta para que se entienda (esto reemplaza el "máximo 3 palabras"): se pone en 2 o 3 líneas, con la palabra clave en dorado.
- **Titular modelo aprobado por Andrés (video 01):** «TU CEREBRO TE ESCONDE LO QUE DESEAS». Funciona porque: (1) es contraintuitivo, pone a tu propio cerebro como culpable; (2) resume el descubrimiento del video (el cerebro filtra lo que no busca); (3) toca el deseo de la audiencia (lo que quieres manifestar); (4) se entiende sin ver el título. Usar esta fórmula en las próximas: **[sujeto cercano: tu cerebro, tu mente] + [verbo inesperado: te esconde, te miente, te sabotea] + [lo que la audiencia desea]**.
- Antes de dibujar, contarle a Andrés cómo se haría y esperar su visto bueno.

## Referencia de estilo enviada por Andrés (2026-12-20)
Miniaturas de un canal sobre YouTube con un **personaje recurrente**: un muñeco caricaturesco calvo, azul-grisáceo, con ojos cansados o escépticos, camiseta, siempre en el centro y grande. Alrededor, **objetos explícitos** de lo que trata el video (tablero de pistas, mapa de un camino con fases, dos tarjetas de estadísticas, un portátil con gráfica en caída, hilos de marioneta). Texto arriba en **una cinta o titular enorme** de 2 a 5 palabras, con colores saturados (rojo, blanco, amarillo). Todo se entiende sin leer el título.
- Andrés no quiere las miniaturas hechas a mano en SVG: **se generan con Google Flow** (flow.google.com, con los créditos de su cuenta). El Miniaturista escribe los prompts y Andrés los genera, o los genera el agente si tiene acceso a su navegador.

## Cómo se generan ahora (decisión de Andrés, 2026-12-20)
- **Se generan con Magnific** (plan Premium de Andrés), modelo Nano Banana Pro (`imagen-nano-banana-2`), 16:9, 2 variantes en una llamada (`count: 2`, ~75 créditos cada una). Esto reemplaza la prohibición anterior de usar Magnific para miniaturas.
- Estilo: caricatura con personaje recurrente (muñeco calvo, cabeza redonda lila, ojos grandes muy expresivos, camiseta), el objeto o escena clave muy explícito, foco dorado y fondo violeta con estrellas, titular en cinta dorada con letras oscuras y la palabra clave en dorado brillante. El modelo escribe bien el texto en español; revisar igual la ortografía.
- Descargar de `pikaso.cdnpk.net` (host habilitado), pasar a 1280×720 y revisar a 168×94.
- Prompt base (video 01) guardado en `miniaturas/prompts/video-01.txt`.

## Prohibido
- Caras reales, fotos, más de 3 palabras, texto que repita el título, colores fuera de la paleta.

## Entrega
- Dos versiones (A y B) por video, para probar cuál funciona mejor, en `youtube/video-XX/miniatura-a.png` y `miniatura-b.png`.
- Al publicar: YouTube solo aplica la miniatura si el canal está verificado con teléfono (youtube.com/verify).
