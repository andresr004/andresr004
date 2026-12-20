---
name: foco-dorado
description: Estilo visual y de edición "Foco Dorado" del canal Mente Cuántica. Úsalo SIEMPRE que diseñes escenas, bocetos, miniaturas, Reels o videos largos del canal, o cuando Andrés pida "el estilo del canal", "como el del gorila" o "Foco Dorado".
---

# Foco Dorado: estilo de edición de Mente Cuántica

Aprobado por Andrés el 2026-12-20. **El estilo se define por el TEXTO de este skill, no por un video.** `reels/reel-01/` es solo un ejemplo de nivel de calidad y del flujo técnico (voz Kokoro em_alex, sonido de Mixkit, ver `sfx/NOTAS.md`). **Nunca lo copies como plantilla:** cada video inventa escenas, composiciones, personajes y movimientos nuevos dentro de estas reglas, para que no se vean repetidos. Bocetos aprobados como dirección (no como plantilla): `referencias/gorila-en-el-foco.svg` y `referencias/puerta-de-luz.svg`.

## Cómo pedírselo a un editor humano
"Motion graphics 2D estilo explainer: ilustración vectorial flat (plana) con siluetas a contraluz, luz de contorno (rim light), brillo (glow) y parallax por capas, al estilo de Kurzgesagt pero en paleta violeta noche y dorado."

## La idea
"Lo invisible se ilumina." Todo está en sombra menos lo importante, que recibe **una luz dorada fuerte**. El espectador siente que se le revela algo que no veía.

## Reglas visuales (obligatorias)
1. **Siluetas, no diagramas.** Personajes y objetos en silueta oscura, con un **borde de luz** (dorado en el protagonista, violeta en los secundarios). Nada de esquemas, flechas o infografías planas como escena principal. El "cerebro galaxia" fue rechazado por eso.
2. **Una sola fuente de luz fuerte** por escena: un reflector, una puerta, un sol bajo o una ventana. Con halo, rayos y suelo iluminado.
3. **Capas de profundidad (mínimo 3):** primer plano oscuro en silueta (público, árboles, rocas), plano medio con el protagonista en la luz y fondo con degradado y estrellas o niebla.
4. **Paleta:**
   - Fondo: degradado de `#05040E` a `#1B0E45` y `#3A1670` (violeta noche).
   - Luz y protagonista: dorado `#F5D76E`, con su punto más brillante en `#FFF1B8`.
   - Bordes secundarios: violeta `#9B8CFF`.
   - Siluetas: `#07050F` / `#0B0816`.
   - Texto: blanco `#FFFFFF`, y en dorado la palabra clave.
   - Acento cálido opcional en el horizonte: `#B0478F` → `#F59E5B`.
5. **Brillo (glow) suave** en bordes y luces. Nunca colores planos sin degradado en el fondo.
6. **Tipografía:** Space Grotesk. Título en bold de 70–80 px (en 1080×1920), centrado, 2 líneas como máximo, con la palabra clave en dorado. **Sin el texto "MENTE CUÁNTICA" ni ninguna marca escrita dentro de los videos** (Andrés pidió quitarlo, 2026-12-20).
7. **Inspiración, no copia:** se toma de Kurzgesagt la riqueza de luz, profundidad y degradados, pero no sus personajes, su paleta multicolor ni sus composiciones. Nada de 3D.

## Animación (para HyperFrames)
- **Lo que dice la voz, se ve en pantalla (Andrés, 2026-12-20).** Las escenas deben ser GRÁFICAS y literales: si el narrador dice "cerebro", aparece un cerebro; si dice "coche", un coche; "periódico", un periódico; "dinero", un billete. Cada palabra clave del guion tiene su objeto visible (en silueta con borde de luz, nunca diagrama plano), que entra justo cuando se dice. Las metáforas abstractas (faros, lentes) solo acompañan, no reemplazan al objeto concreto.
- **Detalle y escenario completos (Andrés, 2026-12-20).** El objeto se dibuja con detalle reconocible y dentro de su escenario, no como un ícono: si dice "imagina una mansión", se ve una mansión (columnas, muchas ventanas encendidas, escalinata, jardín), no una casita; si dice "compras un coche y aparecen coches iguales", se ve la calle con edificios, faroles y muchos coches iguales circulando (con estelas de movimiento). La escena es artística (luz, profundidad, atmósfera) sin perder esos detalles concretos. Nunca íconos pegados encima de la escena.
- **Todo se mueve, nada es una imagen plana** (pedido de Andrés): los personajes caminan, saltan, giran la cabeza; las líneas y gráficas se dibujan y crecen; las luces se encienden, barren y titilan; las partículas flotan; el público se mueve. Si el guion dice que algo pasa (camina, sube, cae), se anima esa acción.
- En SVG, anima siempre un `<g>` interior, nunca el que tiene `transform="translate(...)"`, o el elemento salta de lugar.
- La escena arranca en penumbra y **la luz se enciende** sobre el protagonista, que es el momento de revelación.
- Movimiento lento de cámara (zoom o paneo suave) y capas a distintas velocidades (parallax) para dar profundidad.
- Partículas doradas flotando, los rayos de luz respiran y los bordes se dibujan con un trazo.
- Subtítulos grandes palabra por palabra, con la palabra clave en dorado y brillo.
- Cortes cada 3–5 s en los Reels. Música ambiental misteriosa por debajo de la voz.

- **Personajes siempre iguales a los del Reel 1** (corrección de Andrés): silueta negra con UN arco de luz sobre la cabeza y nada más. Sin líneas de brazos con destellos ni adornos nuevos. Las escenas cambian; el diseño del personaje no.
- **Giros y escalas en SVG:** usa `transformOrigin` en porcentajes de la caja del elemento (manecilla de reloj: "50% 100%"; cuerpo que se inclina: "50% 100%"; objeto que gira sobre sí mismo: "50% 50%"). Nunca "0px 0px" ni coordenadas del lienzo: el elemento se sale de su sitio (las manecillas se salían del reloj en el Reel 2).
- **Revisión obligatoria antes de programar:** extrae un fotograma cada 2 segundos y míralos todos; busca piezas fuera de lugar, textos encimados y objetos que se salen de su contenedor.

## Sonido (analizado del referente con Gemini)
- **Nunca silencio absoluto:** un colchón de ambiente o un zumbido grave suave todo el tiempo.
- **Cada movimiento visual lleva su sonido**, sutil y por debajo de la voz: *whoosh* en transiciones y zooms, *pop* o *click* cuando aparece un texto u objeto, *riser* (tono que sube) antes de una revelación, impacto suave cuando se enciende la luz o cae un dato clave.
- **Música:** electrónica ambiental y cinematográfica, misteriosa, siempre un paso por debajo de la voz. Cambia de ánimo por sección: más ligera al explicar, tensa en el conflicto, épica en el clímax.
- **De dónde sale el sonido:** música electrónica y efectos REALES de Mixkit (mixkit.co, gratis, uso comercial sin atribución). Andrés rechazó los efectos sintéticos hechos por código: suenan artificiales. Nunca Magnific. Cómo se mezcla: `reels/reel-01/` (música a ~0,28 de volumen, efectos entre 0,15 y 0,45, voz al frente).
- **Volumen de la música (corrección de Andrés, 2026-12-20): debe ir BAJA.** En el video largo 01 quedó demasiado fuerte a -22 LUFS. Regla: música a unos **-34 LUFS**, al menos **12 dB por debajo de la voz**, y con ducking (que baje aún más mientras habla el narrador: `sidechaincompress` de ffmpeg con la voz como control). Solo sube un poco en pausas o momentos dramáticos sin voz. Antes de renderizar, mide con `ffmpeg -af ebur128` la voz y la música por separado.
- **Cambios de música SIEMPRE progresivos** (corrección de Andrés): nunca un corte brusco entre pistas o secciones. Usa un crossfade de 3 a 5 segundos (`acrossfade` de ffmpeg, con curvas suaves como `qsin`), haz coincidir el cambio con una pausa de la voz o un cambio de escena, y prefiere pocas pistas (1 o 2 por video) en lugar de muchas.
- **Rotación obligatoria:** la música y los efectos salen de la biblioteca `sonido/` (25 pistas y 64 efectos de Mixkit). Antes de sonorizar, ejecuta `python3 sonido/elegir.py <video> [animo]` y usa lo que devuelve; nunca repitas la pista del video anterior. Ver `sonido/README.md`.
- **Mezcla:** la voz manda. La música y los efectos bajan cuando entra la voz y solo suben en los momentos dramáticos.

## Formatos
- **Reels, TikTok y Shorts:** 1080×1920, máximo 60 s, con la estructura de `metodo-reels-andres.md` (gancho contraintuitivo en "tú", historia, moraleja, CTA).
- **YouTube largo:** 1920×1080, con la estructura de `estructura-guion-viral.md`.
- **Miniaturas:** una sola silueta con borde de luz, un foco dorado y 2–4 palabras en grande.

## Prohibido
- Efectos de sonido sintéticos generados por código.
- Usar Magnific o gastar sus créditos en videos y escenas (la única excepción son las miniaturas: ver miniaturas/ESTRUCTURA.md).
- Diagramas planos como escena principal, emojis, 3D, fotos reales o caras reales.
- Más de una luz fuerte que compita en la misma escena.

## Cómo editar un video (flujo aprobado por Andrés, 2026-12-20)
1. **Primero el wireframe, nunca el video.** No se renderiza nada hasta que Andrés apruebe. Arma el wireframe en Claude Design (Artifact de tipo Design, sin design system: estilo Foco Dorado) con dos pizarras:
   - **Capa de cine:** una escena de muestra con los efectos numerados y explicados, más subtítulos, música y efectos de sonido.
   - **Storyboard:** una tarjeta por escena con minuto, título, el boceto de la escena, las palabras de la voz que hacen aparecer cada objeto y una línea de qué pasa.
2. **Bocetos dibujados de verdad**, no fotos del borrador ni íconos pegados encima. Se generan con `youtube/video-01/gen/frames2.py` (piezas detalladas: cerebro, ojo, mansión, calle con coches, periódico, piano, dados, bombilla, puerta, reloj, billete, montaña, roca, plan, estadio), se renderizan a PNG con Playwright y se suben como assets del wireframe.
3. **Lo que dice la voz se ve**, con detalle y en su escenario (ver reglas de Animación). Andrés rechazó: ícono amarillo encima de la escena, "casita medio hecha" por mansión y coches sueltos sin calle.
4. **Capa de cine en todo el video** (como en `reels/reel-01`, bloque "CAPA CINE"): brillo dorado que respira, polvo dorado flotando, destello cálido + flash + golpe de cámara (zoom 110 % → 100 %) en cada cambio de escena, viñeta y grano de película. El flash no debe lavar la imagen: si el corte ya es oscuro (iris negro), baja el flash.
5. **Sonido:** música a −34 LUFS con ducking bajo la voz, 1 o 2 pistas con crossfade de 3–5 s en una pausa; efectos reales de Mixkit en cada movimiento.
6. Con el wireframe aprobado: escenas animadas en HyperFrames que reproduzcan los bocetos, `check --json` sin errores, render, revisión de fotogramas por escena y entrega.

## Video largo de YouTube: flujo técnico (video-01, 2026-12-20)
- Proyecto: `youtube/video-01/`. Las escenas se generan con Python (`gen/lib.py` piezas, `gen/scenes.py` escenas, `gen/build.py` arma `index.html` con subtítulos; `gen/mix.py` mezcla música y efectos). Reutiliza las piezas, pero inventa escenas nuevas en cada video.
- Voz: un bloque de Kokoro por sección del guion (em_alex, es, velocidad 0.95), unidos con 1,4 s de pausa y normalizados a -16 LUFS. Tiempos de palabra con faster-whisper (pasar audio como numpy, la versión de `av` instalada falla con archivos) y corregir nombres propios mal transcritos.
- Música: ver la sección de Sonido (−34 LUFS, ducking, 1–2 pistas). El video-01 salió a −22 LUFS con 5 pistas y cruces de 1,5 s: Andrés lo corrigió por fuerte y brusco. Efectos Mixkit por evento, en `sfx/`.
- Fondos y suelos más anchos que el cuadro (x -400) para que los paneos de cámara no dejen bordes negros.
- Un guion de ~700 palabras da ~4 min de voz, no 10–12: para un video más largo, el guion debe tener ~1.600 palabras.
