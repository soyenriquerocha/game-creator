# Seguridad

Si encuentras una falla, no abras un issue público. Repórtala en privado desde
[Security, Report a vulnerability](https://github.com/soyenriquerocha/game-creator/security/advisories/new). Cuenta qué
hiciste, qué pasó y qué esperabas. No mandes llaves ni datos reales.

## Qué hace el plugin en tu computadora

- No trae hooks, ni servidores MCP, ni programas que corran solos.
- `check.py` solo lee archivos. `shoot.py` abre tu juego en un navegador sin ventana, desde un servidor que solo ve tu
  computadora.
- Las herramientas para esculpir necesitan instalar paquetes de Python. Claude te pide permiso según tu configuración.
- Los juegos cargan three.js, y Doce Pedidos también sus letras, desde `cdn.jsdelivr.net`.
- Los juegos guardan en tu navegador la calidad de imagen que le acomoda a tu equipo, y Doce Pedidos también tu mejor
  marca. Ningún ejemplo manda datos a un servidor.
