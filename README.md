# Los juegos de Alex y Hans

> [!CAUTION]
> 🔴 **¡Aviso! Todo el código de este repositorio se ha creado mediante vibe coding.**

**[🎮 Jugar en línea](https://pierregermain.github.io/HALEX/)**

Videojuegos sencillos hechos con los dibujos de Alex y Hans. Se abren desde `index.html`.

- **Monstruo contra Lobo** (Alex): `juegos/monstruo-vs-lobo.html`
- **Pavo Láser** (Hans): `juegos/pavo-laser.html`
- **Oreo y Lula** (Elena, nombre provisional): `juegos/oreo-y-lula.html`. La historia completa está en `juegos/juego-de-elena.md`

## TODO: dibujos que faltan

Pavo Láser (Hans) usa ahora dibujos del juego de Alex. Faltan los de Hans:

- [ ] **Copo de nieve de Hans**: ahora usa `img/copo.png`, que es de Alex.
- [ ] **Láser de Hans**: ahora usa `img/rayo.png`, que es de Alex.

Monstruo contra Lobo (Alex):

- [x] Fondo del nivel 1 Bosque
- [x] Fondo del nivel 2 Tormenta y duende malo con metralleta
- [x] Nivel 3 De los pinos: fondo, dinosaurio cabeza de Karnotaurio y nube de spray
- [ ] **Bala de la metralleta** (ahora usa el rayo pequeño)
- [ ] ¿En qué nivel sale el gigante de los pinchos? (ahora no sale)

Oreo y Lula (Elena):

- [x] Parte 1, el bosque
- [x] Partes 0, 2, 3, 4 y 5
- [x] Elegir dificultad al empezar la partida
- [ ] Confirmar con Pierre las dudas de `juegos/juego-de-elena.md` (Eva, quién da la medicina, las cosas rojas)
- [x] Vidas por dificultad (Baja 9, Media 6, Difícil 3)

Otros dibujos que faltan para quitar lo que todavía no es vuestro:

- [ ] Sol (antes marcaba la vuelta al prado en Pavo Láser)
- [ ] Corazón para las vidas (ahora es el texto "Vidas")
- [ ] Botones ◀ ▶ ▲ y botón de disparar (ahora son círculos finos)
- [ ] Sonidos (los juegos están en silencio hasta que los hagáis)

Por decidir o comprobar:

- [ ] Probar los tres niveles en un iPhone de verdad (hasta ahora solo en capturas del ordenador)
- [ ] ¿Una pulsación por salto? Ahora el salto se repite si se mantiene ▲
- [ ] ¿Una pulsación por disparo también en Pavo Láser? Ahora dispara sin parar si se mantiene el botón
- [ ] Confirmar quién dibujó el copo y el rayo (llegaron para el juego de Alex)

## Releases

Preview to play on the iPhone (public Claude artifact):

| Date | Link | Version | Snapshot | What changed |
|------|------|---------|----------|--------------|
| 2026-12-28 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798483832-7d7e | [releases/2026-12-28-1798483832-7d7e](releases/2026-12-28-1798483832-7d7e/index.html) | Oreo y Lula: choose Baja (9 lives), Media (6) or Difícil (3), explore wider Bakrooms corridors and tap Figaro’s eyes five times to unlock levels 1 to 5. |
| 2026-12-28 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798483115-aa97 | [releases/2026-12-28-1798483115-aa97](releases/2026-12-28-1798483115-aa97/index.html) | Oreo y Lula: each new collision with a Bakrooms wall costs one life. Holding against the same wall costs only one life. |
| 2026-12-28 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798482549-5bc3 | [releases/2026-12-28-1798482549-5bc3](releases/2026-12-28-1798482549-5bc3/index.html) | Oreo y Lula: 8 lives, faster Figaro, cats hide behind trees, levels 1 to 4 in the selector and the three flasks keep their liquid levels after a perfect mix. |
| 2026-12-28 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798481973-c6ab | [releases/2026-12-28-1798481973-c6ab](releases/2026-12-28-1798481973-c6ab/index.html) | Oreo y Lula: each flask now shows the liquid level even when the browser skips the texture, including the third mixture and Figaro’s finished medicine. |
| 2026-12-28 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798481655-9fc2 | [releases/2026-12-28-1798481655-9fc2](releases/2026-12-28-1798481655-9fc2/index.html) | Oreo y Lula: full-body portraits of Oreo, Lula and Figaro. The level selector shows levels 1 to 5. Tap “¡TOCA para jugar!” to start at level 0. |
| 2026-12-28 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798481110-bbff | [releases/2026-12-28-1798481110-bbff](releases/2026-12-28-1798481110-bbff/index.html) | Oreo y Lula: title audio on selection, visible liquid in all three flasks and automatic victory narration after the meows. The game waits for both recordings to finish before allowing a return to the menu. |
| 2026-12-28 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798479546-9d5d | [releases/2026-12-28-1798479546-9d5d](releases/2026-12-28-1798479546-9d5d/index.html) | Oreo y Lula: 22 new MP3 recordings for the title, forest effects, Bakrooms, Mafia's potion, Eva, Figaro's house and both endings |
| 2026-12-28 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798475721-c56a | [releases/2026-12-28-1798475721-c56a](releases/2026-12-28-1798475721-c56a/index.html) | Oreo y Lula: recorded story comments, long meows (forest entrance and cure), Figaro's growl when he appears and sometimes when he returns, Alex's boings for jumps, Hans's boing for crossing a river, salto only over the maze's red objects |
| 2026-12-25 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798172131-e768 | [releases/2026-12-25-1798172131-e768](releases/2026-12-25-1798172131-e768/index.html) | Oreo y Lula: recorded meows, good ones for Oreo and Lula and a bad one for Figaro |
| 2026-12-25 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798171931-d919 | [releases/2026-12-25-1798171931-d919](releases/2026-12-25-1798171931-d919/index.html) | Oreo y Lula: DJ Mafia mixing mini-game (three records, three flasks); scenes can no longer be skipped too fast |
| 2026-12-25 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798171523-cc41 | [releases/2026-12-25-1798171523-cc41](releases/2026-12-25-1798171523-cc41/index.html) | Oreo y Lula: recorded sounds (jump, walk, mud, water, moving tree), 10 lives, slower Figaro, easier hiding |
| 2026-12-25 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798170943-137c | [releases/2026-12-25-1798170943-137c](releases/2026-12-25-1798170943-137c/index.html) | Oreo y Lula: parts 0 to 5 (opening, labyrinth, DJ Mafia, Eva, sleeping Figaro), with buttons to test each part |
| 2026-12-25 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798170809-6e21 | [releases/2026-12-25-1798170809-6e21](releases/2026-12-25-1798170809-6e21/index.html) | Oreo y Lula: first recorded sounds, jump and boink |
| 2026-12-25 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1798170293-5173 | [releases/2026-12-25-1798170293-5173](releases/2026-12-25-1798170293-5173/index.html) | New game Oreo y Lula (Elena), part 1 the forest: rivers, moving plants, hiding from Figaro; 1000 life for testing |
| 2026-12-12 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1797070901-d56f | [releases/2026-12-12-1797070901-d56f](releases/2026-12-12-1797070901-d56f/index.html) | Monstruo contra Lobo: one star per press, holding the button no longer keeps firing |
| 2026-12-12 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1797070658-3c63 | [releases/2026-12-12-1797070658-3c63](releases/2026-12-12-1797070658-3c63/index.html) | Nivel 3 De los pinos: Alex's pine background and the Carnotaurus-head dinosaur with spray gun |
| 2026-12-12 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1797070513-13fa | [releases/2026-12-12-1797070513-13fa](releases/2026-12-12-1797070513-13fa/index.html) | Nivel 2 Tormenta: Alex's storm background, title and the bad goblin with machine gun as enemy |
| 2026-12-12 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1797070335-eaaa | [releases/2026-12-12-1797070335-eaaa](releases/2026-12-12-1797070335-eaaa/index.html) | Monstruo contra Lobo: Nivel 1 Bosque (wolves, Alex's forest background) and Nivel 2 Tormenta (falling things, giant) |
| 2026-12-11 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1797002900-3b1e | [releases/2026-12-11-1797002900-3b1e](releases/2026-12-11-1797002900-3b1e/index.html) | Pavo Láser: drawings only on white paper (laser = rayo drawing, snow = copo drawings) |
| 2026-12-11 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1797002800-7ed0 | [releases/2026-12-11-1797002800-7ed0](releases/2026-12-11-1797002800-7ed0/index.html) | No sounds used in either game; sound engine kept for new sounds |
| 2026-12-11 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1797002774-e26a | — | Sound engine removed (replaced 30 s later by 7ed0) |
| 2026-12-11 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1796990507-dfff | [releases/2026-12-11-1796990507-dfff](releases/2026-12-11-1796990507-dfff/index.html) | Monstruo contra Lobo: drawings only on white paper |
| 2026-12-11 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1796990294-d026 | — | No copy/translate menu on long press |
| 2026-12-11 | https://claude.ai/artifact/SW1TK48U1uHv4bXSgy7MY2 | 1796990198-062f | — | First preview: landscape, falling drawings, spiky-ball giant |

Every republish keeps the same link, so older versions live in `releases/<date>-<version>/`: a full copy of the published files (open its `index.html` to play that version). The two earliest releases were published before this folder existed and have no snapshot.

For each new release: publish, copy the published files into `releases/<date>-<version>/`, and add a row here.
