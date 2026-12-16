# DESIGN.md · unsolclik

Sistema de disseny de **unsolclik**, fotografia esportiva a La Garriga. Fes-lo servir com a referència abans de crear qualsevol peça nova: la web, les galeries privades, els pòsters, els carrusels, les històries o els vídeos.

## 1. Idea

- **Les fotos manen.** La resta de l'interfície és crema, negra i tipogràfica, i deixa tot el color a les fotos.
- **Un sol accent: el taronja.** Serveix per al que es clica, per als preus i per a la paraula clau d'una frase. Mai com a decoració.
- **Ritme editorial:** lletra molt gran, línies fines i molt aire entre seccions.
- **Esport real:** fotos pròpies i persones reals. Res de fotos de banc d'imatges, ressenyes inventades ni xifres que no siguin certes.

## 2. Colors

| Rol | Valor | Ús |
|---|---|---|
| Fons | `#f1eee8` | Fons de la pàgina (crema) |
| Superfície | `#f8f6f2` | Targetes i caixes |
| Tinta | `#121110` | Text principal, seccions fosques (`#0f0e0d`) |
| Text secundari | `#655f57` | Dates, comptes de fotos, textos petits (contrast 5,4:1 sobre el fons) |
| Línia | `#dcd6cc` | Separadors d'un píxel |
| Accent | `#ff5a1f` | Fons de franges i targetes de marca, sempre amb text **negre** a sobre (6:1) |
| Accent per a botons | `#d4440e` | Botons amb text blanc (4,5:1) |
| Accent per a text | `#c83d0b` | Text taronja sobre crema (paraules clau, preus) |
| D'acord | `#1f8a4c` | Confirmacions |

Regles:
- No posis text blanc petit sobre el taronja clar `#ff5a1f`, perquè no es llegeix bé.
- No facis servir lila, degradats ni brillantors.
- Les seccions fosques (`#0f0e0d`) van amb text blanc, i el text secundari hi va al 50-70 % d'opacitat.

## 3. Lletra

| Ús | Font | Pes | Mida |
|---|---|---|---|
| Títols i xifres | **Archivo** | 600 (títols), 500 (frases grans) | 38-132 px, interlineat 0,88-0,94, espaiat -0,05 em |
| Text | **Figtree** | 400 / 500 / 600 | 15-17 px, interlineat 1,5 |
| Etiquetes "(Índex)" | Figtree | 500 | 13 px, entre parèntesis, seguides d'una línia fina |

Les xifres tenen `font-variant-numeric: tabular-nums`. Res de majúscules seguides en textos llargs.

## 4. Logo

- El logotip `unsolclik.`: "uns", l'ull-objectiu i "l" en tinta o en blanc, i "clik." en taronja.
- Sobre foto o fons fosc va en blanc. Sobre crema, en tinta.
- Al web es dibuixa amb `marca/logo-blanc.png` com a màscara: el 58,8 % de l'esquerra pren el color del text i la resta va en taronja.

## 5. Espais i formes

- Marge lateral: `clamp(16px, 3vw, 40px)`. Amplada màxima del contingut: uns 1.150 px.
- Entre seccions: `clamp(72px, 11vw, 150px)`.
- Arrodoniment: 4-6 px a les fotos i les targetes. Botons i cercadors en píndola (999 px).
- Línies d'1 px en lloc d'ombres. Màxim dues caixes una dins de l'altra.

## 6. Components

- **Botó principal:** píndola amb accent i text blanc, d'un verb més un objecte ("Reserva la sessió", "Busca"), de 44 px d'alçada com a mínim.
- **Botó secundari:** píndola amb vora d'1 px.
- **Índex d'esports:** files amb el nom de l'esport en lletra gegant. A l'ordinador, en passar-hi el ratolí, apareix la foto, les altres files s'apaguen i el nom es desplaça a la dreta i es posa taronja. Al mòbil, cada fila porta una miniatura.
- **Rodet "Moments":** fons negre, fotos a la mateixa alçada i comptador gran (`08 / 12`). Sense peu de foto. A l'ordinador queda fixat mentre baixes; al mòbil es llisca amb el dit.
- **Franja de xifres:** fons taronja amb text negre i només dades reals (fotos publicades, esports, municipis, clubs).
- **Targeta de pack:** superfície amb vora d'1 px, etiqueta "Places limitades", preu en Archivo gran i botó principal.

## 7. Moviment

Les corbes són:
- `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` per a entrades i hovers;
- `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)` per al menú i el preloader.

La durada és de 150-300 ms per als hovers i de 500-900 ms per al menú, el preloader i l'entrada del logo.

Permès:
- l'entrada del logo a la portada (una sola vegada);
- la frase "Qui som" que s'encén paraula per paraula;
- el rodet horitzontal fixat;
- la foto que segueix el ratolí a l'índex;
- el zoom d'1,03 a les fotos en passar-hi el ratolí;
- el cursor taronja a l'ordinador.

Prohibit:
- targetes o seccions que apareixen a mesura que baixes;
- parallax sobre text;
- carrusels automàtics;
- elements inclinats.

Amb "moviment reduït" activat no es mou res i tot queda visible.

## 8. Fotos

- Sempre fotos pròpies, i a les vistes prèvies, amb la marca d'aigua d'unsolclik.
- **Menors:** mai en publicitat o venda (Pack, vals, pòsters). A les galeries i les xarxes, només amb el permís de les famílies.
- Retall: 4:5 o 3:4 per a xarxes i targetes, i apaïsat per a la portada de l'ordinador.
- No poses textos explicatius sota les fotos.

## 9. Textos

- Escriu en català, de tu, proper i directe. Frases curtes amb una idea concreta: un lloc, un esport, un moment ("la pilota abans del xut").
- Els títols han de dir alguna cosa concreta; els botons, un verb i un objecte.
- No posis ressenyes ni xifres inventades. A la web no surt "Vallès Oriental": en lloc d'això, posa els noms dels municipis.

## 10. Accessibilitat

- Contrast mínim de 4,5:1 per al text normal (els valors de la secció 2 ja ho compleixen).
- Zones tàctils de 44 px com a mínim, i focus visible amb una vora taronja de 2 px.
- Text alternatiu a totes les fotos, i etiquetes visibles als camps dels formularis.
