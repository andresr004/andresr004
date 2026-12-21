# Plan del proyecto: canal de ciencia + mente con IA

**Concepto:** temas de mente, manifestación y espiritualidad (los que les funcionan a Laín García Calvo y Javi Rodríguez) explicados con ciencia real, al estilo Kurzgesagt. En español.

**Meta:** publicar todos los días un video largo de YouTube y un corto en Reels, TikTok y Shorts, de forma automática.

## Fases
1. **Investigación:** virales de los referentes → 10 ideas → la más fuerte que no esté usada. Ver `fase1-prueba-ideas.md` e `ideas-usadas.md`.
2. **Guiones:** dos especialistas.
   - **Guionista de YouTube:** guion largo con la plantilla de `estructura-guion-viral.md` y fuentes reales.
   - **Guionista de Reels:** del guion largo saca **3 guiones cortos**, cada uno con un gancho, un ángulo y un estudio distintos. Cada Reel se publica en Instagram, TikTok y YouTube Shorts.
3. **Referentes y producción:** escenas, imágenes, animación y voz con IA; todo en una carpeta de Drive por video.
4. **Edición:** montaje, subtítulos, música, formatos vertical y horizontal (la diseñamos juntos).
5. **Publicación y medición:** publicación diaria; lo que funcione mejor alimenta la fase 1.

6. **Notificaciones y rendición de cuentas:** cada vez que se publica, Andrés recibe un aviso con los links. Además recibe un informe diario o semanal: qué se publicó, vistas, comentarios y qué idea sigue. Canales posibles: notificación push al celular (de la tarea programada), correo con Gmail, o WhatsApp con Zernio. **Elegido: Telegram** (bot propio con la API oficial de Telegram): avisos de cada publicación, estadísticas y errores. Reemplaza a WhatsApp.

**Cómo corre:** una tarea programada diaria en la nube abre una sesión nueva que ejecuta las fases 1 a 6 en orden. La publicación se hace con Zernio, que puede publicar al momento o dejar programado a una hora. Todo queda registrado en este repositorio.

Ninguna fase se programa hasta que Andrés lo diga.

## Meta final: la "oficina"
Cuando el flujo funcione, cada fase será un agente con su rol (Investigador, Guionista, Productor, Editor, Publicador) más un Jefe que coordina. Andrés tendrá una **oficina visual** donde ver a cada agente, revisar lo que hizo y hablar con él para corregirle o enseñarle. Por eso, todo lo que hace cada fase deja registro en este repositorio: así se puede auditar en la oficina.

## Pendientes (al 2026-12-20)
- [ ] Andrés: elegir referentes visuales para definir el estilo propio (fase 3).
- [ ] Andrés: reconectar WhatsApp Business en Zernio (Connections) y luego probar el aviso (fase 6).
- [x] Cuentas del canal "Mente Cuántica" conectadas en Zernio (cuenta 2): Instagram @mente.cuanticaoficial y YouTube. 
- Zernio cuenta 2 = Instagram y YouTube. Zernio cuenta 3 = TikTok @mente.cuantica1 y Facebook Mente.cuantica (conectadas y verificadas).
- [x] API key de Zernio cuenta 3 (Facebook + TikTok) guardada en Network secrets (zernio.com). Falta la de la cuenta 2 (Instagram + YouTube): el entorno solo admite una clave por sitio.
- [x] Marca: foto de perfil y portadas en `marca/`. Facebook actualizado por Zernio (foto, portada, bio). Instagram, TikTok y YouTube: Andrés los cambia a mano (Zernio no lo permite).
- [ ] Andrés: guardar la clave de Gemini en Network secrets del entorno, para que la tarea diaria pueda usarla.
- [ ] Verificar las fuentes del guion 01 antes de publicar.
- [ ] Diseñar juntos la edición (fase 4) y hacer la primera prueba de producción con el Reel 1.
- [ ] Al final: programar la tarea diaria y construir la oficina.

## Oficina (creada 2026-12-20)
Página: https://claude.ai/artifact/9y4dX1K1ut1qKQZNWxASio
Agentes (sesiones en la nube, cada uno con su rol): Jefe session_017FF1X3nCJJZDHmf42botzS · Investigador session_017FF1WzveThVjZWhVGgReFk · Guionista YouTube session_017FF1WzHfUxyk9Mnj11Y1aP · Guionista Reels session_017FF1X2Hj1iwv6ZG9WnG4Ym · Productor-Editor session_017FF1X3qUFUcHjsmGeGGNpd · Publicador session_017FF1X1AdMNhYnt2LpRH69b · Miniaturista session_017FF1WzY1SPufxjok7K7Dv5
Todos recreados el 2026-12-21 a pedido de Andrés para usar el mismo modelo nuevo que el chat principal (los chats anteriores siguen existiendo, pero ya no se usan). Los subagentes de la producción heredan el modelo del chat principal: no fijarles otro.

## Reglas de publicación (Andrés, 2026-12-20)
- Descripción que enganche fuerte en la primera línea (gancho contraintuitivo en "tú") + CTA "Comenta PALABRA".
- Solo **3 hashtags** relevantes para posicionar (ej.: #manifestación #neurociencia #mentecuántica).
- YouTube Shorts: título con gancho y #shorts.

## Publicaciones
- 2026-12-20 · Reel 1 «El gorila invisible»: Instagram https://www.instagram.com/reel/DhLdGRth2zn/ · YouTube https://www.youtube.com/watch?v=LqQqnaPyU7g · TikTok https://www.tiktok.com/@mente.cuantica1/video/7721441387824073985 · Facebook https://www.facebook.com/watch/?v=1488209639448520
- 2026-12-20 · Video largo 01 «Tu cerebro SÍ puede manifestar» (4:09): https://www.youtube.com/watch?v=97NCitFjpis

## Tarea diaria programada (2026-12-20)
- "Mente Cuántica · producción diaria" (trig_01LVuPKJWXJ95gsegGoGFgCh): todos los días a las 6:11 a. m. (Colombia) despierta el chat principal (session_017FF1WyuPXmbZRQTgkEY5Y5), que ya tiene las claves, y hace las fases 1 a 6.
- Programación: Reels en las 4 redes (Instagram, YouTube Shorts, TikTok y Facebook) a las 10:00, 14:00 y 17:00; video largo de YouTube a las 10:00 (cambio de Andrés del 21-dic: así el bot puede enviarlo a quien comente los Reels).
- Claves: se leen del documento privado de Google Drive "Mente Cuántica · Claves (privado, no compartir)" (fileId 1Rdf-aVGexNGx-NMtAdd32zAeeNaiv8HF2y509Urte8s), autorizado por Andrés. Al leerlo, Drive devuelve los guiones bajos como "\_": hay que quitar esas barras antes de usar las claves. Nunca copiar las claves a este repositorio.
- 2026-12-20 · Reel 2 «Las 43 fotos» (58 s): programado para las 19:00 en Instagram, YouTube Shorts y TikTok (versión corregida; sin texto de marca; posts de Zernio 6b28649e8ac42628ec69dc98 y 6b2864a2e0447c1fd20125fb).
- 2026-12-20 · Reel 2 «Las 43 fotos» PUBLICADO a las 19:00: Instagram https://www.instagram.com/reel/DhMJV2dBgi_/ · YouTube https://www.youtube.com/watch?v=ZDx4omEIcHc · TikTok https://www.tiktok.com/@mente.cuantica1/video/7721540725023804679
- 2026-12-20 · Reel 2 «Las 43 fotos» en Facebook: https://www.facebook.com/watch/?v=1654525076151595

## Bot de comentarios (como ManyChat), activo desde 2026-12-21
Con las automatizaciones de comentario de Zernio: quien comenta la PALABRA del CTA recibe un mensaje privado con el video completo, y además una respuesta pública.
- Activas: GORILA y SUERTE, en Instagram (cuenta 2, perfil 6b27fc8a114b5a9c9351b579) y Facebook (cuenta 3, perfil 6b27ffa3806a90656bd740a4). Son de toda la cuenta (cualquier publicación).
- Cómo crear una nueva (una por palabra y por red): `POST https://zernio.com/api/v1/comment-automations` con `profileId`, `accountId`, `name`, `trigger: "comment"`, `keywords: ["PALABRA"]`, `matchMode: "word"`, `typoTolerance: true`, `dmMessage` (saludo con `{{first_name}}` y una frase del tema), `dmMessageVariations` (1 o 2), `buttons: [{type:"url", title:"Ver video completo", url:<link>}]`, `commentReply` ("¡Listo! Te lo acabo de enviar por mensaje 📩") con `commentReplyVariations`, `repeatPolicy: {mode:"once"}`, `isActive: true`.
- El link: si el video largo del día aún no se publica, usa el del canal (https://www.youtube.com/@mentecuantica-i6u) y actualiza el botón con el link directo cuando salga a las 10:00 (`PATCH /v1/comment-automations/{id}`).
- Solo responde comentarios hechos después de activarla. Para comentarios anteriores: `POST /v1/inbox/comments/{postId}/{commentId}/private-reply`.
- **REGLA FIJA de Andrés (2026-12-21): cada palabra clave de un guion se activa SIEMPRE, sin que él lo pida, en TODAS las redes posibles**, en el mismo momento en que se programa el video:
  - Instagram y Facebook: mensaje privado + respuesta pública (como arriba).
  - YouTube (cuenta 2, accountId 6b27fd5806c4221db9d099ab) y TikTok (cuenta 3, accountId 6b28038a42662f5e76915930): no permiten mensaje privado, así que solo `commentReply` (respuesta pública; en YouTube con el link, en TikTok remitiendo al canal de YouTube porque los links no se pueden pulsar), sin `dmMessage` ni `buttons`.
  - Antes de dar un video por programado, comprueba con `GET /v1/comment-automations?profileId=...` que su palabra está activa en las 4 redes. Activas hoy: GORILA y SUERTE en las 4.
- 2026-12-21 · Reel 1 «El oso blanco» (62 s): programado 10:00 en las 4 redes (posts 6b29248f80546f595ad93861 y 6b2924968b9a61e4a39b641e). Palabra: OSO.
- 2026-12-21 · Reel 2 «El premio más grande» (58 s): programado 14:00 en las 4 redes (posts 6b2926669c023e08ebf089b2 y 6b29266ce4b8f17a98966911). Palabra: PRESIÓN.

## Lecciones de la producción diaria
- MINIATURA OBLIGATORIA (error del 21-dic: el largo salió sin miniatura). El campo `thumbnail` en mediaItems NO la aplica. Tras publicar: subir la miniatura (presign) y llamar `POST /v1/posts/_/update-metadata` con platform youtube, videoId, accountId y thumbnailUrl. Luego descargar https://i.ytimg.com/vi/VIDEO_ID/maxresdefault.jpg y compararla con la nuestra. No avisar a Andrés hasta verla aplicada.
- (21-dic) El video largo va PRIMERO y se publica a las 10:00; por eso la tarea arranca a las 6:11.
- (21-dic) El Productor-Editor no renderiza sin la aprobación de Andrés del wireframe (él se lo pidió en ese chat). Pedirle la aprobación por Telegram con el link apenas esté el wireframe.
- (21-dic) A los subagentes: "la música empieza en el segundo N de la canción" se malinterpreta como silencio inicial. Decir: "usa la parte de la canción desde su segundo N y que suene desde el primer segundo del video".
- (21-dic) La cadena loudnorm -32/-34 + ducking deja la música casi inaudible (-48 dB): añadir +4 a +8 dB al final para quedar 15–19 dB bajo la voz.
- (21-dic) Para cambiar solo el audio no hace falta volver a renderizar: `ffmpeg -i reel.mp4 -i voz -i musica -i sfx ... -c:v copy`.
- 2026-12-21 · Reel 3 «Intenta no dormirte» (60 s): programado 17:00 en las 4 redes (posts 6b29298024d9dbfa9876c88f y 6b29298458abbcac1c5d34a8). Palabra: SOLTAR.
- 2026-12-21 · Video largo «Cuanto más lo persigues, más se aleja (la ciencia de soltar)» (8:24): publicado ~10:00 en YouTube, https://www.youtube.com/watch?v=QusV2wqw-wQ (post 6b293c8441602cff6ef59cec). Bots OSO/PRESIÓN/SOLTAR (IG, FB, YT) apuntan a este enlace.
