# Parte de texto: sentimiento de comentarios de YouTube en español

## 1. Vídeo analizado
- **Título:** Camin, J Abecia - Tranquilo (Videoclip Oficial)
- **Canal:** Camin
- **URL:** https://www.youtube.com/watch?v=XaLKjmcOAIM
- **Por qué este vídeo:** es una canción urbana/flamenca española muy comentada, con público joven que escribe con jerga, emojis y faltas de ortografía, lo que pone a prueba al clasificador.

## 2. Selección de la muestra
Se descargaron 600 comentarios con la librería `youtube-comment-downloader`, en el orden "más relevantes" de YouTube. Se eliminaron duplicados, comentarios de 3 caracteres o menos y los que no estaban en español (detector `langdetect`). Se analizaron los primeros **300** comentarios en español que cumplían estas condiciones.

## 3. Clasificador
Modelo `pysentimiento/robertuito-sentiment-analysis` (RoBERTuito, preentrenado con tuits en español), que asigna a cada comentario una etiqueta POS / NEU / NEG y una probabilidad (confianza) para cada clase.

## 4. Resultados

| Sentimiento | Comentarios | % |
|---|---|---|
| Positivo | 138 | 46,0 |
| Neutral | 130 | 43,3 |
| Negativo | 32 | 10,7 |
| **Total** | 300 | 100 |

## 5. Revisión manual (10 comentarios)

| n | Comentario | Predicción | Mi interpretación |
|---|---|---|---|
| 203 | "Ola me yamo José Andrés... es la mejor canción ke escuchado..." | POS (0.94) | POS. Correcto |
| 266 | "Después comentaré a estoy hay que echarle un buen Ketama 👌👌👍" | NEU (0.49) | POS. Es un elogio comparándolo con Ketama |
| 152 | "El gallo y el zafiro, no hay na más que desi" | NEU (0.50) | POS. Expresión de admiración |
| 9 | "esta noche el gallo rompe youtube" | NEU (0.55) | POS. Predice que será un éxito |
| 233 | "madre mia se juntas estas bestias........" | NEG (0.93) | POS. "Bestias" es un halago en jerga |
| 226 | "Camina hacia la izquierda en el minuto cero..." | NEU (0.82) | NEU. Broma sin valoración |
| 196 | "bro esto es rreal que lo de llueve llueve... me lo has copiao abecia?" | NEG (0.84) | NEG. Acusa (medio en broma) de plagio |
| 109 | "Primera vez que la escucho, pura verdad" | POS (0.82) | POS. Correcto |
| 5 | "Cada vez que ase un vídeo en tu casa se nota grana..." | NEG (0.38) | POS. Elogia Granada y su arte |
| 175 | "Yo no sé la de veces que la he escuchado ya 🔥🔥❣️" | NEU (0.68) | POS. Le encanta la canción |

En 4 de los 10 comentarios coincido con el modelo.

## 6. Análisis
**Sentimiento dominante:** predomina el positivo (46 %), seguido muy de cerca del neutral (43,3 %), y el negativo es minoritario (10,7 %). Es lógico en el videoclip de una canción, donde comentan sobre todo fans. Aun así, en la revisión manual muchos comentarios "neutrales" eran en realidad elogios: el modelo no reconoce bien los halagos indirectos ni la jerga ("rompe youtube", "no hay na más que desi"), así que el porcentaje real de positivos probablemente sea mayor.

**Caso 1 – la jerga confunde al modelo:** "madre mia se juntas estas bestias........" se clasifica como NEG con una confianza muy alta (0.93). Para el modelo "bestias" es una palabra negativa, pero en el lenguaje coloquial significa "cracks", así que el comentario es claramente positivo. Es un error grave porque el modelo está muy seguro de algo incorrecto.

**Caso 2 – faltas de ortografía y baja confianza:** "Vengo de tiktok a ver este tema y es inpresionante suge conpadre que ablas la realidad dios te bendiga" sale NEG con solo 0.39 de confianza, cuando es un comentario muy positivo. Las faltas ("inpresionante", "ablas") y hablar de "la realidad" despistan al modelo. Los casos de baja confianza (celda 6) son justo los que más fallan.

## 7. Limitaciones
- El modelo está entrenado con tuits, no con comentarios de YouTube.
- No entiende bien la ironía, la jerga ni el contexto del vídeo.
- Las faltas de ortografía y los emojis bajan mucho la calidad de la predicción.
- La muestra son los comentarios "más relevantes", que no tienen por qué representar a todos.
- `langdetect` puede fallar con comentarios muy cortos.

**Valoración general:** al revisar a mano los comentarios etiquetados como negativos, se observa que muchos no tienen nada de negativo: son elogios escritos con jerga, faltas de ortografía o expresiones coloquiales que el modelo interpreta mal. Por tanto, el 10,7 % de negativos está sobreestimado, y el sentimiento real del vídeo es todavía más positivo de lo que indica el clasificador.


