# Reglas del proyecto

## Imágenes

- Toda imagen que se use o que nos pasen (iconos, logos, personajes, fondos) se guarda como archivo en la carpeta `img/`, con un nombre claro (p. ej. `img/icono-monstruo-vs-lobo.png`).
- Los juegos y el menú cargan la imagen desde ese archivo (`img/...`), nunca incrustada en base64 dentro del HTML.
- Al reemplazar una imagen, la anterior no se borra: se renombra con un sufijo (p. ej. `-viejo`) para poder volver atrás.

## Solo nuestros dibujos

- En los juegos solo se ven los dibujos de Hans y Alex, sobre papel blanco: nada de fondos, paisajes, partículas, destellos, emojis ni formas dibujadas por código.
- Si algo del juego necesita imagen (un disparo, una bola, un objeto), se saca de uno de sus dibujos o se les pide que lo dibujen.
- Solo se permite el texto necesario (vidas, metros, mensajes) y los botones táctiles, en tinta azul (#23308f) y sin emojis, hasta que dibujen los suyos.

## Releases

- Cada vez que se publica la vista previa (artifact), se añade una fila en `README.md` → `## Releases` con fecha, enlace, versión y qué cambió.
- Y se guarda una copia de los archivos publicados (`index.html`, `juegos/`, `img/*.png` sin los `-original.jpg` ni `-viejo`) en `releases/<fecha>-<versión>/`, para poder volver atrás.

## Sonidos

- Los juegos no usan ningún sonido hasta que Hans y Alex creen los suyos. El motor de sonido (`beep()` y el AudioContext) se queda en cada juego; solo se quitan las llamadas.
- Los sonidos nuevos que graben se guardan como archivos (p. ej. `sonidos/salto.mp3`), igual que las imágenes.

## Para continuar en otra sesión

- **Estado:** lo pendiente está en `README.md` → `## TODO`. La última versión publicada es la primera fila de `## Releases`.
- **De quién es cada juego:** Monstruo contra Lobo es de Alex; Pavo Láser es de Hans. Preguntar si no está claro para quién es un dibujo.
- **Ajustes fáciles:** las constantes con comentario al principio de cada juego (vidas, velocidades, metros, estrellas para vencer a cada enemigo).

### Niveles de Monstruo contra Lobo

| Nivel | Fondo y cartel | Enemigo | Se pasa al |
|-------|----------------|---------|------------|
| 1 Bosque | `fondo-bosque.png`, `nivel-1-bosque.png` | Lobos | vencer 8 lobos |
| 2 Tormenta | `fondo-tormenta.png`, `nivel-2-tormenta.png` | Duende malo con metralleta; caen rayos, bombas y copos | vencer al duende |
| 3 De los pinos | `fondo-pinos.png`, `nivel-3-pinos.png` | Dinosaurio cabeza de Karnotaurio con spray | vencer al dinosaurio (fin) |

Para añadir un nivel hay que tocar: `fondos`, `titulos`, la aparición del jefe (`gig.tipo`), su ataque (`spikes`), el paso de nivel al vencerlo, y los textos de inicio y final.

### Cuando llega un dibujo nuevo

1. Guardar la foto en `img/<nombre>-original.jpg`. Las hojas de nivel suelen llegar de lado.
2. Sacar las piezas (fondo, cartel, enemigo, disparo) con `herramientas/dibujos.py`; las instrucciones están al principio del archivo.
3. Mirar el resultado antes de usarlo: que no queden letreros, trozos de otros dibujos ni bordes de la mesa.

### Probar y publicar

- No hay node. El juego se prueba con Chrome sin ventana (`--headless=new --screenshot`, 844×390, iPhone en horizontal) sobre una copia temporal que simula la partida llamando a `update(.016)` en bucle.
- Publicar: `publish_files` del conector claude-artifacts, slug `ce8150bd-dad2-4b48-9b79-b762eea26ce7`, con `base_version` = la versión en vivo (`get_artifact`). Basta con enviar los archivos cambiados.
- Después: copia en `releases/` y fila en el README.
- `galeria.html` enseña todas las imágenes de `img/`. La lista es fija: hay que regenerarla al añadir dibujos. No se publica.

## Agent skills

### Issue tracker

Issues and specs live in local Markdown under `.scratch/<feature-slug>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the five default triage labels. See `docs/agents/triage-labels.md`.

### Domain docs

The single-context layout uses the root `GLOSSARY.md` and `docs/adr/`. See `docs/agents/domain.md`.
