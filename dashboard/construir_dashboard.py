"""Genera dashboard.html (un solo archivo, sin internet) con los resultados que existan en ../resultados.
Uso, desde la carpeta LLM:  uv run python PF/dashboard/construir_dashboard.py
No incluye textos ciudadanos ni números de solicitud; el vocabulario del clasificador va cifrado con hash."""
import base64, json
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline, make_union

AQUI = Path(__file__).resolve().parent; PF = AQUI.parent; RES = PF/'resultados'
M32 = 0xFFFFFFFF
def h53(s):
    h1, h2 = 0xDEADBEEF, 0x41C6CE57
    u = s.encode('utf-16-le')
    for i in range(0, len(u), 2):
        c = u[i] | u[i+1] << 8
        h1 = ((h1 ^ c)*2654435761) & M32; h2 = ((h2 ^ c)*1597334677) & M32
    h1 = ((h1 ^ h1 >> 16)*2246822507) & M32; h1 ^= ((h2 ^ h2 >> 13)*3266489909) & M32
    h2 = ((h2 ^ h2 >> 16)*2246822507) & M32; h2 ^= ((h1 ^ h1 >> 13)*3266489909) & M32
    return 4294967296*(2097151 & h2) + h1
b64 = lambda a: base64.b64encode(a.tobytes()).decode()

d = pd.read_excel(PF/'datos/pqrs_flandes_gb9w-jt96.xlsx')
d.columns = ['id','fecha','tipo','anonima','texto','estado','delegada','origen']
df = d[d.origen=='PQRDS'].drop_duplicates('texto').reset_index(drop=True)
base = pd.read_csv(RES/'predicciones_base.csv')
assert (base.id.values == df.id.values).all()
CL = df.tipo.value_counts().index.tolist(); ix = {k:i for i,k in enumerate(CL)}
EV = json.load(open(RES/'metricas.json'))['clases_evaluables']; assert CL[:5] == EV

modelos = [dict(k='B0', n='Clase mayoritaria', runs=[dict(s=None, p=[ix[v] for v in base.b0], c=None)]),
           dict(k='B1', n='TF-IDF', runs=[dict(s=None, p=[ix[v] for v in base.b1], c=base.b1_confianza.round(3).tolist())])]
for k,n,f in [('M1','BETO','predicciones_beto.csv'),('M2','LoRA sobre BETO','predicciones_lora.csv'),('M3','Qwen 2.5 con ejemplos','predicciones_fewshot.csv'),
              ('M4','Gemma 4 con ejemplos','predicciones_fewshot_gemma.csv')]:
    runs = []
    if (RES/f).exists():
        q = pd.read_csv(RES/f)
        for s,g in q.groupby('semilla'):
            g = g.drop_duplicates('id').set_index('id').reindex(df.id)
            if g.pred.isna().any(): print(f'{n}: semilla {s} incompleta, se omite'); continue
            assert (g.tipo.values == df.tipo.values).all()
            # «Otro tipo» (respuesta fuera de las cinco clases evaluables) se guarda en la clase no evaluable menos
            # frecuente: la vista la agrupa en «Otras» y no altera el macro-F1; se comprueba que no genere aciertos.
            otro = g.pred.eq('Otro tipo'); assert not (otro & g.tipo.eq(CL[-1])).any()
            runs.append(dict(s=int(s), p=[ix[CL[-1] if o else v] for v, o in zip(g.pred, otro)], c=g.confianza.round(3).tolist()))
        runs.sort(key=lambda r: r['s'] != 42)
    modelos.append(dict(k=k, n=n, runs=runs))

vw = TfidfVectorizer(strip_accents='unicode', ngram_range=(1,2), min_df=2, sublinear_tf=True)
vc = TfidfVectorizer(strip_accents='unicode', analyzer='char_wb', ngram_range=(3,5), min_df=2, sublinear_tf=True)
m = make_pipeline(make_union(vw,vc), LogisticRegression(C=1.0, class_weight='balanced', max_iter=3000, random_state=42)).fit(df.texto, df.tipo)
lr = m[-1]; vw, vc = (t for _,t in m[0].transformer_list)
claves = np.array([h53('w:'+t) for t in vw.get_feature_names_out()]+[h53('c:'+t) for t in vc.get_feature_names_out()], dtype='<f8')
assert len(set(claves)) == len(claves)
orden = [list(lr.classes_).index(k) for k in CL]; W = lr.coef_[orden]; esc = float(np.abs(W).max()/32767)
clf = dict(n=len(claves), k=b64(claves), idf=b64(np.r_[vw.idf_,vc.idf_].astype('<f4')), w=b64(np.round(W.T/esc).astype('<i2')), esc=esc, b=lr.intercept_[orden].tolist())

datos = dict(clases=CL, nEval=len(EV), y=[ix[v] for v in df.tipo], anio=df.fecha.str.extract(r'(20\d\d)')[0].astype(int).tolist(),
             pal=df.texto.str.split().str.len().tolist(), modelos=modelos, clf=clf)
html = (AQUI/'plantilla.html').read_text().replace('/*DATOS*/null', json.dumps(datos, ensure_ascii=False, separators=(',',':')))
(AQUI/'dashboard.html').write_text(html)
print('dashboard.html', round(len(html)/1e6,2), 'MB,', len(claves), 'rasgos; modelos listos:', [x['n'] for x in modelos if x['runs']])
if __import__('sys').argv[-1] == '--prueba':
    t = df.texto.sample(300, random_state=1)
    json.dump(dict(t=t.tolist(), p=m.predict_proba(t)[:,orden].tolist()), open('/tmp/paridad.json','w'))
