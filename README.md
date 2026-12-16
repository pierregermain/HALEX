# Los juegos de Alex y Hans

Videojuegos sencillos hechos con los dibujos de Alex y Hans. Se abren desde `index.html`.

- **Monstruo contra Lobo** (Alex): `juegos/monstruo-vs-lobo.html`
- **Pavo Láser** (Hans): `juegos/pavo-laser.html`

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

Preview to play on the iPhone (claude.ai artifact, private until shared from its page):

| Date | Link | Version | Snapshot | What changed |
|------|------|---------|----------|--------------|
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
