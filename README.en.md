<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-en-static.svg">
    <img alt="Game Creator. On the left, a sand skiff crosses dunes at dusk. On the right, a delivery rider crosses a rainy city at night." src="assets/hero-en.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/Claude_Code-Plugin-D97757?style=for-the-badge&logo=claude&logoColor=white&labelColor=0A0A0B" alt="Claude Code plugin"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge&labelColor=0A0A0B" alt="MIT license"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Idioma-Espa%C3%B1ol-0A0A0B?style=for-the-badge&labelColor=0A0A0B" alt="Español"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/Lang-English-D97757?style=for-the-badge&labelColor=0A0A0B" alt="English"></a>
</p>

**Tell Claude about the game in your head and it builds it in 3D.** It opens in the browser, on a computer or a phone. You
don't need to code or open Blender.

[Play Doce Pedidos](https://www.tododeia.com/docs/videojuego-3d-claude/doce-pedidos/index.html) · [Install](#install) · [Ask for your game](#ask-for-your-game) · [Full guide, in Spanish](https://www.tododeia.com/community/videojuego-3d-claude)

## The two games inside

<table>
<tr>
<td width="50%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/doce-pedidos-foto.webp"><img src="assets/doce-pedidos.webp" alt="Doce Pedidos gameplay: the motorcycle dodges cars on a wet neon street" width="100%"></picture></td>
<td width="50%"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/leeward-foto.webp"><img src="assets/leeward.webp" alt="Leeward gameplay: the skiff runs down dunes and leaves tracks in the sand" width="100%"></picture></td>
</tr>
<tr>
<td valign="top"><b>Doce Pedidos</b> (Twelve Orders). Deliver twelve dinners by motorcycle before they go cold. Near misses charge your turbo. <a href='https://www.tododeia.com/docs/videojuego-3d-claude/doce-pedidos/index.html'>Play it here</a>, in Spanish.</td>
<td valign="top"><b>Leeward.</b> A sand skiff on dunes at dusk. Lanterns and stone rings buy you more daylight.</td>
</tr>
</table>

Both ship complete, with their code. Claude studies them to build yours: one shows how open land works, the other how a
city with traffic works.

## Install

In your terminal:

```bash
claude plugin marketplace add soyenriquerocha/game-creator
claude plugin install game-creator@game-creator
```

Restart Claude Code, then ask for a game in plain words:

```text
Make me a game about a courier crossing the city at night
```

**On claude.ai or the app?** Download `game-creator.skill` from the
[latest release](https://github.com/soyenriquerocha/game-creator/releases/latest) and upload it as it is, without opening
it.

## Ask for your game

"Make me a surfing game at dawn" is enough to start the skill, and it answers in your language. Claude Code also gets
three commands. They speak Spanish:

| Command | What it does |
|---|---|
| `/game-creator:nuevo` | Asks a few questions and builds the game in parts, showing you each one |
| `/game-creator:corrige` | Changes one thing, keeps the previous version and tests again |
| `/game-creator:revisa` | Lists what is missing before you share it, without changing anything |

<p align="center"><img src="assets/proceso-en.svg" alt="The order of work: first the scene, then movement, then the rules, last the finish" width="100%"></p>

The order saves you time. If the motorcycle feels wrong, a score won't fix it.

## What the skill contains

| Folder | Contents |
|---|---|
| [`assets/starter`](skills/game-creator/assets/starter) | The engine: light, haze, shadows, particles, camera, controls and sound. Also Leeward |
| [`examples/doce-pedidos`](skills/game-creator/examples/doce-pedidos) | The motorcycle game, complete |
| [`references`](skills/game-creator/references) | What Claude reads before each part: light, movement, streets and cities, models, publishing |
| [`scripts/sculpt`](skills/game-creator/scripts/sculpt) | Sculpts people, rocks and boats. Uses Blender under the hood |
| [`scripts/shoot.py`](skills/game-creator/scripts/shoot.py) | Photographs the game so Claude can see it and fix it |
| [`scripts/check.py`](skills/game-creator/scripts/check.py) | Finds missing files, leftovers of the examples and games that ignore touch |

## Run the examples

```bash
git clone https://github.com/soyenriquerocha/game-creator
cd game-creator/skills/game-creator
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://localhost:8000/examples/doce-pedidos/` or `http://localhost:8000/assets/starter/`. On Windows,
use `py` instead of `python3`. Opening the file directly won't work, because browsers block modules there.

## What you need

- Claude Code for the plugin, or a Claude account where you can upload skills.
- Git, to install the plugin.
- A current browser with internet access: three.js loads from jsDelivr.
- Python 3 to check and photograph a game. Photographs use Playwright. Sculpting needs Python 3.13 and packages that take
  a while to install. Claude tells you first.

## What it doesn't do

- It makes browser games. It doesn't export to app stores, Steam or consoles.
- The examples are single player. Multiplayer isn't included.
- The first result is rarely the good one. Expect a few rounds of changes.
- It hasn't been tested on a real phone, only at phone size in a desktop browser. Webcam control is documented and also
  untested.

## Credits

[three.js](https://threejs.org) (MIT) draws the 3D. Doce Pedidos uses
[Bungee](https://fonts.google.com/specimen/Bungee) and [Barlow Condensed](https://fonts.google.com/specimen/Barlow+Condensed).
The covers in this repo use [Dela Gothic One](https://fonts.google.com/specimen/Dela+Gothic+One) and
[Barlow](https://fonts.google.com/specimen/Barlow). All four are under the SIL OFL.

Made by [Enrique Rocha](https://www.instagram.com/soyenriquerocha/) for the [tododeia](https://www.tododeia.com) community.

[MIT license](LICENSE) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md)
