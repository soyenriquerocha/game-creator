---
name: corrige
description: Cambia una sola cosa de un juego ya hecho sin tocar lo demás. Solo se usa cuando la persona escribe /game-creator:corrige.
argument-hint: "[qué viste y cuándo]"
disable-model-invocation: true
---
<!-- Copyright (c) 2026 Enrique Rocha (@soyenriquerocha) · tododeia.com · id er-5c360d91 -->

# Corregir sin romper lo demás

Lo que vio la persona: $ARGUMENTS

Trabaja con la skill `game-creator` de este plugin. Habla en español sencillo, de tú.

1. Encuentra el juego en la carpeta. Si hay varios, pregunta cuál.
2. Reproduce lo que vio: llega a ese momento con `shoot.py` y mira la foto. Si no lo puedes ver, dilo y pide un detalle más.
3. Guarda una copia de los archivos que vas a cambiar en `versiones/<fecha-hora>/`, junto a la carpeta del juego y nunca adentro.
4. Cambia solo eso. Si para arreglarlo hay que mover otra cosa, explícalo antes de hacerlo.
5. Llega otra vez al mismo momento, compara con la foto de antes y juega una partida completa sin dibujar.
6. Di qué cambió, qué no tocaste y cómo regresar a la versión anterior.
