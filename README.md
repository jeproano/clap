# Clap 👏

Kahoot musical para fiestas. La tele (o una laptop conectada a la bocina) crea la sala y reproduce la música desde YouTube; cada quien entra desde su celular con el código, propone su categoría, elige canciones y califica.

**Jugar:** https://jeproano.github.io/clap/

## Modos
- **Competencia:** turnos al azar (nadie repite primero hasta que todos pasen), 15 s para calificar de 1 a 5 estrellas, la canción se salva con promedio ≥ 3,5, la mitad + 1 puede pedir la siguiente, cambio de categoría por mayoría y podio al final.
- **Lounge:** cola en orden de llegada, todos califican; si a más de la mitad no le gusta, el siguiente en la cola tiene 10 s para poner otra mientras sigue sonando.

## Técnica
Un solo `index.html`, sin servidor propio: la tele es el árbitro y los celulares se conectan por WebRTC (PeerJS). `src/src.html` es la fuente; `src/build.py` incrusta PeerJS y el generador de QR. Para probar en una sola máquina sin internet: `index.html?local`.
