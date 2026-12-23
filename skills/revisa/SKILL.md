---
name: revisa
description: Revisa un juego antes de compartirlo y entrega la lista de lo que falta, sin cambiar nada. Solo se usa cuando la persona escribe /game-creator:revisa.
argument-hint: "[carpeta del juego]"
disable-model-invocation: true
---
<!-- Copyright (c) 2026 Enrique Rocha (@soyenriquerocha) · tododeia.com · id er-5c360d91 -->

# Revisar antes de compartir

Juego: $ARGUMENTS (si viene vacío, búscalo en la carpeta actual).

Trabaja con la skill `game-creator` de este plugin. No cambies ningún archivo del juego. Habla en español sencillo, de tú.

1. Corre `check.py` sobre la carpeta.
2. Toma fotos del inicio, a los 5, 12 y 20 segundos, del final y del tamaño de un celular vertical. Ábrelas y contesta las preguntas del paso 6 de la skill.
3. Juega una partida completa sin dibujar: empieza, termina y vuelve a empezar.
4. Entrega tres listas cortas: **qué está bien**, **qué hay que arreglar** (lo más grave primero, con el momento en que pasa) y **qué no pudiste comprobar**. La velocidad en un teléfono real va siempre en la tercera.
5. Pregunta cuál quiere arreglar primero.
