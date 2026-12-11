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
