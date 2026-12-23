<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-static.svg">
    <img alt="Game Creator. A la izquierda, un velero cruza dunas al atardecer. A la derecha, un repartidor en moto cruza una ciudad de noche bajo la lluvia." src="assets/hero.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="#instalar"><img src="https://img.shields.io/badge/Claude_Code-Plugin-D97757?style=for-the-badge&logo=claude&logoColor=white&labelColor=0A0A0B" alt="Plugin para Claude Code"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licencia-MIT-22C55E?style=for-the-badge&labelColor=0A0A0B" alt="Licencia MIT"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Idioma-Espa%C3%B1ol-D97757?style=for-the-badge&labelColor=0A0A0B" alt="Español"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/Lang-English-0A0A0B?style=for-the-badge&labelColor=0A0A0B" alt="English"></a>
</p>

**Le cuentas a Claude el juego que traes en la cabeza y te lo arma en 3D.** Se abre en el navegador, en la compu o en el
celular. No tienes que saber programar ni abrir Blender.

[Jugar Doce Pedidos](https://www.tododeia.com/docs/videojuego-3d-claude/doce-pedidos/index.html) · [Instalar](#instalar) · [Cómo pedir tu juego](#cómo-pedir-tu-juego) · [Guía completa](https://www.tododeia.com/community/videojuego-3d-claude)

## Los dos juegos que trae

<table>
<tr>
<td width="50%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/doce-pedidos-foto.webp"><img src="assets/doce-pedidos.webp" alt="Partida de Doce Pedidos: la moto esquiva autos en una calle mojada con neón" width="100%"></picture></td>
<td width="50%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/leeward-foto.webp"><img src="assets/leeward.webp" alt="Partida de Leeward: el velero baja dunas y deja huellas en la arena" width="100%"></picture></td>
</tr>
<tr>
<td valign="top"><b>Doce Pedidos.</b> Repartes doce cenas en moto antes de que se enfríen. Si rozas los autos, cargas turbo. <a href='https://www.tododeia.com/docs/videojuego-3d-claude/doce-pedidos/index.html'>Juégalo aquí</a>.</td>
<td valign="top"><b>Leeward.</b> Un velero sobre dunas al atardecer. Los faroles y los aros de piedra te dan más tiempo de luz.</td>
</tr>
</table>

Vienen completos, con su código. Claude los estudia para armar el tuyo: de uno saca cómo se hace un campo abierto y del
otro cómo se hace una ciudad con tráfico.

## Instalar

En la terminal:

```bash
claude plugin marketplace add soyenriquerocha/game-creator
claude plugin install game-creator@game-creator
```

Cierra y abre Claude Code. Luego escribe:

```text
/game-creator:nuevo un repartidor en moto que cruza la ciudad de noche
```

**¿Usas claude.ai o la app?** Baja `game-creator.skill` de la
[última versión](https://github.com/soyenriquerocha/game-creator/releases/latest) y súbelo sin abrirlo. La
[guía](https://www.tododeia.com/community/videojuego-3d-claude#instalar) trae los pasos del menú. Ahí no están los tres comandos de abajo, pero la skill se activa cuando
pides un juego.

## Cómo pedir tu juego

Con tus palabras. "Hazme un juego de surf al amanecer" ya la activa. También hay tres comandos, solo en Claude Code:

| Comando | Para qué |
|---|---|
| `/game-creator:nuevo` | Te hace unas preguntas y arma el juego por partes. Te enseña cada una y espera tu respuesta |
| `/game-creator:corrige` | Cambia una sola cosa, guarda la versión anterior y vuelve a probar |
| `/game-creator:revisa` | Te dice qué falta antes de compartirlo. No cambia nada |

<p align="center"><img src="assets/proceso.svg" alt="El orden de trabajo: primero la escena, luego el movimiento, después las reglas y al final el cierre" width="100%"></p>

Este orden te ahorra vueltas. Si la moto no se siente bien, ponerle marcador no la arregla.

## Qué trae la skill

| Carpeta | Contenido |
|---|---|
| [`assets/starter`](skills/game-creator/assets/starter) | El motor: luz, neblina, sombras, partículas, cámara, controles y sonido. También Leeward |
| [`examples/doce-pedidos`](skills/game-creator/examples/doce-pedidos) | El juego de la moto, completo |
| [`references`](skills/game-creator/references) | Lo que Claude lee antes de cada parte: luz, movimiento, calles y ciudades, modelos, publicación |
| [`scripts/sculpt`](skills/game-creator/scripts/sculpt) | Para esculpir personas, rocas y barcos. Usa Blender por dentro |
| [`scripts/shoot.py`](skills/game-creator/scripts/shoot.py) | Le toma fotos al juego para que Claude vea cómo va y lo corrija |
| [`scripts/check.py`](skills/game-creator/scripts/check.py) | Busca archivos que faltan, restos del ejemplo y juegos que no se pueden tocar con el dedo |

## Probar los ejemplos en tu compu

```bash
git clone https://github.com/soyenriquerocha/game-creator
cd game-creator/skills/game-creator
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre `http://localhost:8000/examples/doce-pedidos/` o `http://localhost:8000/assets/starter/`. En Windows,
cambia `python3` por `py`. Con doble clic en el archivo no funciona, porque el navegador bloquea los módulos.

## Qué necesitas

- Claude Code para el plugin, o una cuenta de Claude donde puedas subir skills.
- Git, para instalar el plugin.
- Un navegador actual, con internet: three.js se carga desde jsDelivr.
- Python 3 para revisar y tomar fotos. Las fotos usan Playwright. Para esculpir modelos hace falta Python 3.13 y unos
  paquetes que tardan en instalarse. Claude te avisa antes.

## Lo que no hace

- Hace juegos para el navegador. No exporta a la App Store, Steam ni consolas.
- Los ejemplos son para una persona. No incluye multijugador.
- El primer resultado casi nunca es el bueno. Cuenta con varias rondas de cambios.
- No está probada en un teléfono real, solo en tamaño de celular dentro del navegador. El control con la cámara viene
  explicado, pero tampoco está probado.

## Créditos

El 3D lo dibuja [three.js](https://threejs.org) (MIT). Doce Pedidos usa las letras
[Bungee](https://fonts.google.com/specimen/Bungee) y [Barlow Condensed](https://fonts.google.com/specimen/Barlow+Condensed),
y las portadas de este repo, [Dela Gothic One](https://fonts.google.com/specimen/Dela+Gothic+One) y
[Barlow](https://fonts.google.com/specimen/Barlow), todas con licencia SIL OFL.

Lo hice yo, [Enrique Rocha](https://www.instagram.com/soyenriquerocha/), para la comunidad de
[tododeia](https://www.tododeia.com). Si haces un juego, mándame un video jugándolo.

[Licencia MIT](LICENSE) · [Cambios](CHANGELOG.md) · [Seguridad](SECURITY.md)

<!-- marca-agua:inicio -->

---

<sub>Hecho por **Enrique Rocha (@soyenriquerocha)** · [tododeia.com](https://www.tododeia.com)⁠​‌‌​​‌​‌​‌‌‌​​‌​​​‌​‌‌​‌​​‌‌​‌​‌​‌‌​​​‌‌​​‌‌​​‌‌​​‌‌​‌‌​​​‌‌​​​​​‌‌​​‌​​​​‌‌‌​​‌​​‌‌​​​‌⁠</sub>
<!-- marca-agua:fin -->
