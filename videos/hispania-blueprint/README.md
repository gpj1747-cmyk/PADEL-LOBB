# Hispania — From Blueprint to Reality

Vídeo de 15,4 s en 4:5 (1080×1350, 30 fps) de la pala **Hispania de Padel Lobb**. Mismo estilo, montaje y sonido que `../bellator-blueprint` (V2).

## Fidelidad a la pala
- Sin IA generativa: toda la pala sale de la foto de producto `src/1.png`.
- El blueprint se extrae de esa foto (`seg.py` → `seg3.py` → `seg4.py` → `extract.py`): silueta, 60 agujeros, las 9 formas amarillas y rojas del sol con el corazón, contorno de la cara, garganta roja, hueco triangular, mango, letras HISPANIA y logo.
- La foto queda alineada exactamente bajo el dibujo, así que el paso a la pala real es un revelado por máscara, sin deformaciones. Las cotas no llevan cifras.

## Diferencias con Bellator
- `seg3.py`: la silueta sale directamente de la máscara de GrabCut con los huecos rellenos. La garganta de la Hispania es cóncava y el envolvente convexo de Bellator la ensanchaba.
- `extract.py`: el gráfico se detecta por amarillo + rojo dentro de la cara (no por dorado); el puente es la zona roja; el logo es blanco.
- Títulos finales en **Unbounded** (`fonts/`, subida por la marca): «HISPANIA» en blanco y «PADEL LOBB» en el amarillo de la pala.

## Montaje
| Tiempo | Plano |
|---|---|
| 0,0–7,25 | Blueprint: contorno, eje y letras, agujeros y gráfico, puente/corazón, (destello) mango |
| 7,25–10,0 | La línea de escaneo revela la pala real y el fondo pasa a estudio oscuro |
| 10,0–15,4 | Corte a negro y la pala completa con barrido de luz; «HISPANIA · PADEL LOBB» |

Render: `node render.js frames`, `python3 sfx.py` y `ffmpeg -i out/video_mudo.mp4 -i out/audio.wav -c:v copy -c:a aac -b:a 192k -shortest hispania_blueprint.mp4`.

## Puntos a validar
- La foto es de 800×1200 (la pala ocupa unos 370 px de ancho): el revelado y el plano final se ven algo blandos.
- Audio sintético, no escuchado.
