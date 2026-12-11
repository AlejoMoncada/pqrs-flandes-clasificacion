"""Mide el acuerdo entre personas y de las personas con la etiqueta original. Ejecutar desde PF/.

Cada caso tiene dos lecturas, de parejas que rotan entre cuatro personas. Por eso se usa el kappa de Fleiss,
que no exige que sean siempre los mismos dos anotadores. No muestra ni guarda textos.
Intervalos del 95 %: 1.000 réplicas de casos, semilla 42, estratificadas por etiqueta original.
«Ponderado» devuelve a cada tipo su peso real en el corpus, porque la muestra está balanceada.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.metrics import cohen_kappa_score, f1_score

D = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('anotacion')
UMBRAL = 0.60                                              # fijado antes de anotar: por debajo, acuerdo bajo
OPC = ['Petición', 'Solicitud de información', 'Queja', 'Reclamo', 'Denuncia', 'No se puede determinar']; EVAL = OPC[:5]
m = pd.read_csv('anotacion/clave_no_abrir.csv').set_index('caso')
EQUIPO = sorted(set(m.p1) | set(m.p2)); resp, faltas = {}, []
for persona in EQUIPO:
    p = pd.read_excel(D/f'planilla_{persona}.xlsx', sheet_name='Casos').set_index('Caso')
    suyos = m.index[(m.p1 == persona) | (m.p2 == persona)]
    assert p.index.is_unique and set(p.index) == set(suyos), f'Planilla de {persona}: faltan o sobran casos'
    vacios = sorted(p.index[p.Tipo.isna()]); malos = sorted(p.index[p.Tipo.notna() & ~p.Tipo.isin(OPC)])
    if vacios or malos: faltas.append(f'{persona}: casos vacíos {vacios}, valores no válidos en {malos}')
    resp[persona] = p.Tipo
if faltas: sys.exit('Planillas incompletas.\n' + '\n'.join(faltas))
for c in ('1', '2'): m['l' + c] = [resp[q][i] for i, q in m['p' + c].items()]
for nombre, arch, col in (('B1', 'base', 'b1'), ('BETO', 'beto', 'pred'), ('LoRA', 'lora', 'pred')):
    q = pd.read_csv(f'resultados/predicciones_{arch}.csv')
    if 'semilla' in q: q = q[q.semilla == 42]               # semilla fija, no la mejor
    m[nombre] = q.set_index('id')[col].reindex(m.id).values; assert m[nombre].notna().all()

total = pd.read_csv('resultados/particiones.csv').tipo.value_counts()
peso = m.tipo.map(total / m.tipo.value_counts()).to_numpy(float); uno = np.ones(len(m))
t, l1, l2 = (m[c].to_numpy(str) for c in ('tipo', 'l1', 'l2'))
rng = np.random.default_rng(42); est = [np.where(t == k)[0] for k in EVAL]; todos = np.arange(len(m))
replicas = [np.concatenate([rng.choice(i, len(i)) for i in est]) for _ in range(1000)]
def ic(f):
    return dict(valor=round(float(f(todos)), 4), ic95=[round(float(x), 4) for x in np.nanpercentile([f(i) for i in replicas], [2.5, 97.5])])
def fleiss(i, w):
    w = w[i] / w[i].sum(); po = (w * (l1[i] == l2[i])).sum()
    pe = sum((w * ((l1[i] == k).astype(float) + (l2[i] == k)) / 2).sum() ** 2 for k in OPC)
    return (po - pe) / (1 - pe) if pe < 1 else np.nan
def macro(i, *lecturas):
    return f1_score(np.tile(t[i], len(lecturas)), np.concatenate([x[i] for x in lecturas]), labels=EVAL, average='macro', zero_division=0)

cruce = pd.DataFrame(0, index=OPC, columns=OPC)
for a, b in zip(l1, l2):
    a, b = sorted((a, b), key=OPC.index); cruce.loc[a, b] += 1
acuerdan = (l1 == l2) & np.isin(l1, EVAL)
r = dict(n_casos=len(m), lecturas_por_caso=2, umbral=UMBRAL, semilla_modelos=42,
         kappa=ic(lambda i: fleiss(i, uno)), kappa_ponderado=ic(lambda i: fleiss(i, peso)),
         coincidencia=ic(lambda i: (l1[i] == l2[i]).mean()),
         coincidencia_ponderada=ic(lambda i: np.average(l1[i] == l2[i], weights=peso[i])),
         coincidencia_por_pareja={f'{a}-{b}': dict(n=len(g), coinciden=int((g.l1 == g.l2).sum())) for (a, b), g in m.groupby(['p1', 'p2'])},
         persona_vs_etiqueta={q: dict(n=len(s), kappa=round(float(cohen_kappa_score(m.tipo[s.index], s)), 4),
                                      coincidencia=round(float((m.tipo[s.index] == s).mean()), 4)) for q, s in resp.items()},
         macro_f1_muestra_balanceada=dict(personas=ic(lambda i: macro(i, l1, l2)),
                                          **{x: ic(lambda i, v=m[x].to_numpy(str): macro(i, v)) for x in ('B1', 'BETO', 'LoRA')}),
         no_determinados=int((l1 == OPC[5]).sum() + (l2 == OPC[5]).sum()),
         combinaciones=dict(tipos=OPC, valores=cruce.values.tolist()),
         casos_con_acuerdo=dict(n=int(acuerdan.sum()), contradicen_etiqueta=int((l1 != t)[acuerdan].sum()),
                                aciertos_modelo={x: int((m[x].to_numpy(str) == l1)[acuerdan].sum()) for x in ('B1', 'BETO', 'LoRA')}))
(D/'acuerdo.json').write_text(json.dumps(r, ensure_ascii=False, indent=2))
k = r['kappa']
print(f"Kappa: {k['valor']:.3f} {k['ic95']} | ponderado: {r['kappa_ponderado']['valor']:.3f} {r['kappa_ponderado']['ic95']}")
print('Acuerdo bajo' if k['valor'] < UMBRAL else 'Acuerdo suficiente', f'(umbral {UMBRAL})')
print('Detalle:', D/'acuerdo.json')
