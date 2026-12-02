import sys, pandas as pd
from itertools import islice
from youtube_comment_downloader import YoutubeCommentDownloader, SORT_BY_POPULAR
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0

def es_espanol(t):
    try: return detect(t) == "es"
    except Exception: return False

def descargar(url, n=300, salida="../data/comentarios.csv"):
    d = YoutubeCommentDownloader()
    filas = [{"autor": c["author"], "texto": c["text"].strip(), "likes": c.get("votes", 0)}
             for c in islice(d.get_comments_from_url(url, sort_by=SORT_BY_POPULAR), n * 2)]
    df = pd.DataFrame(filas).drop_duplicates("texto")
    df = df[df.texto.str.len() > 3]
    df = df[df.texto.apply(es_espanol)].head(n).reset_index(drop=True)
    df.to_csv(salida, index=False, encoding="utf-8")
    print(f"{len(df)} comentarios guardados en {salida}")
    return df

if __name__ == "__main__":
    descargar(sys.argv[1])