"""Arma la guía de lectura para grabar las voces, a partir de guion.md. Uso: python guia_grabacion.py  →  guia_grabacion.html

La guía no se edita a mano: si cambia el guion, se vuelve a generar.
"""
import html, json, re
from pathlib import Path

A = Path(__file__).resolve().parent; G = (A/'guion.md').read_text()
ORDEN = [1, 2, 3, 4, 5, 11, 6, 7, 8, 12, 9, 10]                      # orden en que se ven en el video
NOMBRE = {'William': 'Alejandro'}                                      # cómo se presenta cada persona
NUEVAS = {11, 12}
esc = {}
for bloque in re.split(r'^## Escena ', G, flags=re.M)[1:]:
    m = re.match(r'(\d+) · (.*?) — (\w+)', bloque)
    if not m: continue
    n = int(m[1]); ve = re.search(r'^\*Se ve: (.*?)\*$', bloque, re.M)
    esc[n] = dict(titulo=m[2], persona=NOMBRE.get(m[3], m[3]), carpeta=m[3].lower(), ve=ve[1] if ve else '', clips=re.findall(r'^\*\*(\d+[a-f])\.\*\* (.+)$', bloque, re.M))
assert sorted(esc) == sorted(ORDEN), 'el orden del video no coincide con las escenas del guion'

TP_CSS = '''.abre { font: inherit; font-weight: 600; padding: .5rem 1rem; min-block-size: 2.75rem; border: .15rem solid var(--tinta); border-radius: .5rem; background: var(--mostaza); color: var(--tinta); cursor: pointer; }
.abre.grande { font-size: 1.1rem; padding: .7rem 1.2rem; }
.abre:focus-visible, #tp button:focus-visible { outline: .2rem solid var(--coral); outline-offset: .15rem; }
#tp { inline-size: 100vw; block-size: 100dvh; max-inline-size: none; max-block-size: none; margin: 0; padding: 0; border: 0; background: var(--tinta); color: var(--papel); }
#tp:modal { overscroll-behavior: contain; }
#tp::backdrop { overflow: hidden; overscroll-behavior: contain; background: var(--tinta); }
#tp[open] { display: grid; grid-template-rows: auto 1fr auto; }
#tp header { display: flex; justify-content: space-between; align-items: center; gap: 1rem; padding: .6rem 1rem; border-bottom: 1px solid #34466e; font-size: .95rem; }
#tp header form { margin: 0; }
#tpZona { overflow-y: auto; padding: 1.5rem clamp(1rem, 6vw, 5rem) 40vh; scroll-behavior: smooth; }
#tpAviso { font-size: calc(var(--tam) * .8); font-weight: 700; color: var(--mostaza); min-block-size: 2.6em; margin: 0 0 1rem; text-wrap: balance; }
#tpTexto { font-size: var(--tam); line-height: 1.5; font-weight: 600; margin: 0; max-inline-size: 34ch; }
#tpTexto span { border-radius: .2em; padding: 0 .08em; transition: opacity .2s; }
#tpTexto .ya { opacity: .38; }
#tpTexto .ahora { background: var(--mostaza); color: var(--tinta); }
#tp footer { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; justify-content: center; padding: .7rem 1rem; border-top: 1px solid #34466e; }
#tp button { font: inherit; font-weight: 600; min-block-size: 2.75rem; padding: .4rem .9rem; border: .12rem solid var(--papel); border-radius: .5rem; background: transparent; color: var(--papel); cursor: pointer; }
#tp #tpJuega { background: var(--mostaza); color: var(--tinta); border-color: var(--mostaza); min-inline-size: 8rem; }
#tp .grupo { display: flex; align-items: center; gap: .35rem; margin-inline-start: .6rem; font-size: .9rem; }
@media print { .abre { display: none; } }'''
TP_HTML = '''<dialog id="tp" aria-label="Teleprompter">
<header><span id="tpDonde"></span><form method="dialog"><button>Cerrar</button></form></header>
<div id="tpZona" tabindex="-1"><p id="tpAviso" aria-live="polite"></p><p id="tpTexto"></p></div>
<footer><button type="button" id="tpAntes">Anterior</button><button type="button" id="tpJuega" autofocus>Empezar</button><button type="button" id="tpRepite">Repetir</button><button type="button" id="tpSigue">Siguiente</button>
<span class="grupo">Velocidad <button type="button" id="tpLento" aria-label="Más lento">−</button><output id="tpPpm"></output><button type="button" id="tpRapido" aria-label="Más rápido">+</button></span>
<span class="grupo">Letra <button type="button" id="tpChica" aria-label="Letra más pequeña">−</button><button type="button" id="tpGrande" aria-label="Letra más grande">+</button></span></footer>
</dialog>'''
TP_JS = '''
(() => {
  const D = JSON.parse(document.getElementById('datos').textContent), $ = id => document.getElementById(id), tp = $('tp');
  let lista = [], i = 0, w = 0, fase = 'codigo', corre = false, reloj = null, ppm = 150, tam = 1, luz = null;
  const espera = (ms, sigue) => { reloj = setTimeout(sigue, ms); };
  const pausa = p => 60000 / ppm * (1 + (/[.?!:]$/.test(p) ? 1.3 : /[,;]$/.test(p) ? .5 : 0) + (p.length > 9 ? .25 : 0));
  function pinta() {
    const c = lista[i], mismos = lista.filter(x => x.escena === c.escena);
    $('tpDonde').textContent = `${c.persona} · Escena ${c.escena}: ${c.titulo} · párrafo ${c.c} (${mismos.indexOf(c) + 1} de ${mismos.length})`;
    $('tpTexto').replaceChildren(...c.texto.split(' ').flatMap((p, k) => { const s = document.createElement('span'); s.textContent = p; if (k < w) s.className = 'ya'; return [s, ' ']; }));
    $('tpPpm').textContent = ppm; tp.style.setProperty('--tam', `calc(clamp(1.7rem, 1rem + 3vw, 3.4rem) * ${tam})`);
    $('tpJuega').textContent = corre ? 'Pausar' : (w || fase !== 'codigo' ? 'Seguir' : 'Empezar');
    $('tpAntes').disabled = i === 0; $('tpSigue').disabled = i === lista.length - 1;
  }
  const aviso = t => { $('tpAviso').textContent = t; };
  function para() { clearTimeout(reloj); corre = false; if (luz) { luz.release().catch(() => {}); luz = null; } }
  function ve(k, limpio = true) { para(); i = Math.max(0, Math.min(lista.length - 1, k)); w = 0; fase = 'codigo'; pinta(); if (limpio) aviso(`Cuando empieces, di el código: «${lista[i].dice}»`); $('tpZona').scrollTop = 0; }
  function paso() {
    const c = lista[i], palabras = $('tpTexto').querySelectorAll('span');
    if (fase === 'codigo') { aviso(`Di el código: «${c.dice}»`); fase = 'cuenta2'; return espera(1800, paso); }
    if (fase === 'cuenta2') { aviso('Espera… 2'); fase = 'cuenta1'; return espera(1000, paso); }
    if (fase === 'cuenta1') { aviso('Espera… 1'); fase = 'texto'; return espera(1000, paso); }
    if (fase === 'texto') {
      if (w >= palabras.length) { palabras.forEach(s => s.className = 'ya'); aviso('Espera dos segundos…'); fase = 'fin'; return espera(2000, paso); }
      aviso('Lee'); palabras.forEach((s, k) => s.className = k < w ? 'ya' : k === w ? 'ahora' : ''); palabras[w].scrollIntoView({ block: 'center' });
      const p = palabras[w].textContent; w++; return espera(pausa(p), paso);
    }
    const sig = lista[i + 1];                                           // fase 'fin'
    if (sig && sig.escena === c.escena) { i++; w = 0; fase = 'codigo'; pinta(); $('tpZona').scrollTop = 0; return paso(); }
    para(); fase = 'codigo'; w = 0; pinta(); $('tpJuega').textContent = 'Repetir escena';
    aviso(`Fin de la escena ${c.escena}. Detén la grabación.` + (sig ? ' Pulsa «Siguiente» para la escena ' + sig.escena + '.' : ' Ya terminaste tu parte.'));
  }
  async function juega() {
    if (corre) { para(); return pinta(); }
    if ($('tpJuega').textContent === 'Repetir escena') { const e = lista[i].escena; ve(lista.findIndex(x => x.escena === e)); }
    corre = true; pinta();
    try { if (navigator.wakeLock) luz = await navigator.wakeLock.request('screen'); } catch { /* sin permiso: sigue igual */ }
    paso();
  }
  document.querySelectorAll('.abre').forEach(b => b.addEventListener('click', () => {
    lista = D.filter(c => c.persona === b.dataset.persona); if (!lista.length) return;
    tp.showModal(); ve(Math.max(0, lista.findIndex(c => c.c === b.dataset.desde)));
  }));
  $('tpJuega').addEventListener('click', juega); $('tpAntes').addEventListener('click', () => ve(i - 1)); $('tpSigue').addEventListener('click', () => ve(i + 1)); $('tpRepite').addEventListener('click', () => ve(i));
  const vel = d => { ppm = Math.max(90, Math.min(230, ppm + d)); $('tpPpm').textContent = ppm; }, letra = d => { tam = Math.max(.6, Math.min(1.8, tam + d)); pinta(); };
  $('tpLento').addEventListener('click', () => vel(-10)); $('tpRapido').addEventListener('click', () => vel(10)); $('tpChica').addEventListener('click', () => letra(-.1)); $('tpGrande').addEventListener('click', () => letra(.1));
  tp.addEventListener('close', para);
  tp.addEventListener('keydown', e => {
    const enBoton = e.target.tagName === 'BUTTON';
    if (e.key === ' ' && !enBoton) { e.preventDefault(); juega(); }
    else if (e.key === 'ArrowRight') ve(i + 1); else if (e.key === 'ArrowLeft') ve(i - 1);
    else if (e.key === 'r' || e.key === 'R') ve(i); else if (e.key === '+') vel(10); else if (e.key === '-') vel(-10);
  });
})();
'''

def segundos(texto): return len(texto.split()) / 2.6                   # ritmo tranquilo: unas 155 palabras por minuto
def reloj(s): return f'{int(s // 60)}:{int(s % 60):02d}'
def parrafo(c, t):
    if '[' in t: return f'<li class="clip pendiente"><span class="cod">{c}</span><div><p class="aviso">Todavía no se graba: faltan los resultados de las planillas.</p></div></li>'
    return f'<li class="clip"><span class="cod">{c}</span><div><p class="lee">{html.escape(t)}</p><p class="dato">Unos {round(segundos(t))} segundos</p></div></li>'

NUM = 'cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce'.split()
datos = [dict(c=c, dice=f'{NUM[n]} {c[-1]}', texto=t, escena=n, titulo=esc[n]['titulo'], persona=esc[n]['persona']) for n in ORDEN for c, t in esc[n]['clips'] if '[' not in t]
personas = []
for n in ORDEN:
    if esc[n]['persona'] not in personas: personas.append(esc[n]['persona'])
secciones = ''
for p in personas:
    mias = [n for n in ORDEN if esc[n]['persona'] == p]; total = sum(segundos(t) for n in mias for _, t in esc[n]['clips'] if '[' not in t)
    nota = '<p class="aviso">Tus escenas ya están hechas con tu voz replicada. Solo hace falta grabarlas si prefieres tu voz directa.</p>' if p == 'Alejandro' else ''
    cuerpo = ''
    for n in mias:
        e = esc[n]; pos = ORDEN.index(n) + 1
        cuerpo += f'''<article class="escena" id="escena-{n}">
<h3>Escena {n} · {html.escape(e['titulo'])}{' <span class="nueva">nueva</span>' if n in NUEVAS else ''}</h3>
<p class="dato">Es la número {pos} de {len(ORDEN)} en el video · archivo: <code>escena-{n:02d}-{e['carpeta'] if p != 'Alejandro' else 'alejandro'}.m4a</code></p>
{f'<p class="ve"><strong>Mientras hablas se ve:</strong> {html.escape(e["ve"])}</p>' if e['ve'] else ''}
<p><button type="button" class="abre" data-persona="{p}" data-desde="{e['clips'][0][0]}">Leer esta escena en el teleprompter</button></p>
<ol class="clips">{''.join(parrafo(c, t) for c, t in e['clips'])}</ol></article>'''
    secciones += f'''<section class="persona" id="{p.lower()}" data-persona="{p}">
<h2>{p}</h2><p class="resumen">{len(mias)} escenas · {sum(len(esc[n]['clips']) for n in mias)} párrafos · unos {reloj(total)} minutos de lectura</p>{nota}<p><button type="button" class="abre grande" data-persona="{p}" data-desde="">Abrir el teleprompter de {p}</button></p>{cuerpo}</section>'''

orden = ''.join(f'<li><a href="#escena-{n}">Escena {n} · {html.escape(esc[n]["titulo"])}</a> <span class="quien">{esc[n]["persona"]}</span></li>' for n in ORDEN)
botones = '<button type="button" data-ver="" aria-pressed="true">Todos</button>' + ''.join(f'<button type="button" data-ver="{p}" aria-pressed="false">{p}</button>' for p in personas)

DATOS = json.dumps(datos, ensure_ascii=False).replace('</', '<' + chr(92) + '/')
PAGINA = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guía para grabar · Una carta y dos sellos</title>
<style>
:root {{ --tinta: #14213d; --papel: #f6ecd9; --hoja: #fffaf0; --coral: #c8451f; --verde: #2f5d62; --mostaza: #e3a72f; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--papel); color: var(--tinta); font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 1.0625rem; line-height: 1.55; overflow-wrap: break-word; }}
main {{ max-width: 46rem; margin: 0 auto; padding: 1.5rem 1.1rem 4rem; }}
h1 {{ font-size: clamp(1.7rem, 1.2rem + 2.4vw, 2.6rem); line-height: 1.15; margin: 0 0 .4rem; text-wrap: balance; }}
h2 {{ font-size: 1.7rem; line-height: 1.2; margin: 2.6rem 0 .2rem; padding-top: 1rem; border-top: .25rem solid var(--tinta); }}
h3 {{ font-size: 1.25rem; line-height: 1.25; margin: 0 0 .3rem; text-wrap: balance; }}
p {{ margin: .5rem 0; text-wrap: pretty; }}
a {{ color: var(--verde); }}
code {{ background: var(--hoja); padding: .1em .35em; border: 1px solid #d8cdb4; border-radius: .25rem; font-size: .9em; }}
.entrada {{ font-size: 1.15rem; max-width: 60ch; }}
.caja {{ background: var(--hoja); border: .15rem solid var(--tinta); border-radius: .5rem; padding: .9rem 1.1rem; margin: 1.2rem 0; }}
.caja h2 {{ border: 0; padding: 0; margin: 0 0 .4rem; font-size: 1.3rem; }}
.caja ol, .caja ul {{ margin: .4rem 0; padding-left: 1.3rem; }}
.caja li {{ margin: .35rem 0; }}
.filtro {{ display: flex; flex-wrap: wrap; gap: .5rem; margin: 1.2rem 0; position: sticky; top: 0; background: var(--papel); padding: .6rem 0; z-index: 1; }}
.filtro button {{ font: inherit; font-weight: 600; padding: .5rem 1rem; min-block-size: 2.75rem; border: .15rem solid var(--tinta); border-radius: 2rem; background: var(--hoja); color: var(--tinta); cursor: pointer; }}
.filtro button[aria-pressed="true"] {{ background: var(--tinta); color: var(--papel); }}
.filtro button:focus-visible, a:focus-visible {{ outline: .2rem solid var(--coral); outline-offset: .15rem; }}
.orden {{ columns: 2 16rem; padding-left: 1.4rem; }}
.orden li {{ break-inside: avoid; margin: .2rem 0; }}
.quien {{ font-size: .85rem; opacity: .75; }}
.resumen, .dato {{ font-size: .92rem; opacity: .8; margin: .15rem 0; }}
.escena {{ background: var(--hoja); border: .15rem solid var(--tinta); border-radius: .5rem; padding: 1rem 1.1rem; margin: 1.1rem 0; }}
.ve {{ font-size: .95rem; border-left: .3rem solid var(--mostaza); padding-left: .7rem; }}
.nueva {{ font-size: .75rem; font-weight: 700; background: var(--coral); color: #fff; padding: .1rem .5rem; border-radius: 1rem; vertical-align: middle; }}
.clips {{ list-style: none; padding: 0; margin: .8rem 0 0; }}
.clip {{ display: grid; grid-template-columns: 3.4rem 1fr; gap: .8rem; padding: .8rem 0; border-top: 1px solid #d8cdb4; }}
.cod {{ font-weight: 700; font-size: 1.15rem; background: var(--tinta); color: var(--papel); border-radius: .4rem; text-align: center; padding: .3rem 0; align-self: start; }}
.lee {{ font-size: 1.3rem; line-height: 1.6; margin: 0; max-width: 60ch; }}
.aviso {{ background: #fbe3c4; border-left: .3rem solid var(--coral); padding: .5rem .7rem; margin: .5rem 0; }}
[hidden] {{ display: none !important; }}
{TP_CSS}
@media print {{ .filtro {{ display: none; }} body {{ background: #fff; }} .persona {{ break-before: page; }} .escena {{ break-inside: avoid; }} }}
</style></head><body><main>
<h1>Guía para grabar</h1>
<p class="entrada">Video del proyecto final: «Una carta y dos sellos». Aquí está lo que lee cada persona, en el orden en que aparece. Elige tu nombre para ver solo tu parte.</p>
<div class="filtro" role="group" aria-label="Ver la parte de una persona">{botones}</div>
<section class="caja"><h2>Cómo grabar</h2><ol>
<li>Usa el celular en un cuarto pequeño, sin ventilador ni eco, a un palmo de la boca.</li>
<li>Haz un archivo por escena, con el nombre que aparece en cada una.</li>
<li>Antes de cada párrafo, di su código (por ejemplo, «tres a») y espera dos segundos. Los códigos se cortan después.</li>
<li>Si te equivocas, espera dos segundos y repite el párrafo completo. No hace falta empezar de nuevo.</li>
<li>Envía los archivos a Alejandro.</li></ol></section>
<section class="caja"><h2>Cómo leer</h2><ul>
<li>Habla como si se lo contaras a un familiar: despacio y con pausas en los puntos.</li>
<li>Puedes cambiar una palabra para que suene natural. <strong>Las cifras no se cambian.</strong></li>
<li>Las cifras ya están escritas en palabras: léelas tal como aparecen.</li>
<li>«TF-IDF» se lee «te efe i de efe». «Macro-F1» se lee «macro efe uno».</li>
<li>Las comillas « » marcan un tipo de solicitud: haz una pausa corta antes de decirlo.</li>
<li>El tiempo de cada párrafo es una referencia de ritmo, no un límite.</li></ul></section>
<section class="caja"><h2>Teleprompter</h2><ul>
<li>Abre el teleprompter en el computador o en una tableta, y graba con el celular.</li>
<li>Pulsa «Empezar»: primero te muestra el código que debes decir, cuenta los dos segundos de espera y después va marcando las palabras a tu ritmo.</li>
<li>Al terminar un párrafo espera dos segundos y pasa solo al siguiente. Se detiene al final de cada escena, para que cortes la grabación.</li>
<li>Teclas: espacio para empezar o pausar, flechas para cambiar de párrafo, R para repetir, + y − para la velocidad.</li></ul></section>
<section class="caja"><h2>Orden del video</h2><ol class="orden">{orden}</ol></section>
{secciones}
</main>
{TP_HTML}
<script type="application/json" id="datos">{DATOS}</script>
<script>
const botones = document.querySelectorAll('.filtro button'), partes = document.querySelectorAll('.persona');
botones.forEach(b => b.addEventListener('click', () => {{
  botones.forEach(o => o.setAttribute('aria-pressed', String(o === b)));
  partes.forEach(p => p.hidden = b.dataset.ver !== '' && p.dataset.persona !== b.dataset.ver);
}}));
</script>
<script>{TP_JS}</script></body></html>
'''
(A/'guia_grabacion.html').write_text(PAGINA)
for p in personas: print(p, [n for n in ORDEN if esc[n]['persona'] == p])
