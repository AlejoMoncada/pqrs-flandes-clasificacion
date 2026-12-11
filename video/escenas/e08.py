"""Escena 8 · La prueba en vivo. La pantalla es el dashboard real, capturado con captura_dashboard.cjs; los textos son inventados."""
from tinta import *
import pandas as pd
I = json.loads((A/'assets/dash/info.json').read_text()); assert '75 %' in I['a']['salida'] and '24 %' in I['b']['salida'] and I['b']['salida'].startswith('Queja')
d = pd.read_csv(A.parent.parent/'resultados/predicciones_base.csv'); auto = d[d.b1_confianza >= .5]; NA, MAL = len(auto), int((auto.b1 != auto.tipo).sum())
e = Escena(8, extra={'8a': .5, '8b': .4})
T = e.t; fuera = T('8c') - .12
SX, SY, SW, SH = 250, 56, 1420, 800           # la pantalla del computador, en pixeles del video
m = f'<path d="M-4000 -3000H14000V3000H-4000z" fill="{PAPEL}"/><circle cx="640" cy="-250" r="520" fill="{MOSTAZA}"/>' + sombra(300, -700, 1150, 120, 38, 160) + f'<path d="M-1200 440H1200V900H-1200z" fill="#b98450" class="t"/>'
m += f'<rect x="{SX - 960 - 34}" y="{SY - 540 - 34}" width="{SW + 68}" height="{SH + 68}" rx="26" fill="{TINTA}" class="t"/><path d="M{SX - 960 - 130} {SY + SH - 540 + 40}h{SW + 260}l60 66h{-SW - 380}z" fill="{ACERO}" class="t"/>'
# B. Las que se asignarían solas, con sus errores
X = 4000; COL = 24; mal = set(rnd.sample(range(NA), MAL)); m += f'<path d="{rasgado(X - 1300, -330, X + 1300, 400)}" fill="{TINTA}"/>'
m += texto(X, -450, f'{NA} cartas superan el umbral de 50 %', 88) + G('tmal', X, -378, texto(0, 0, f'En {MAL} de ellas, TF-IDF se equivoca', 62, '#b23a17'))
for i in range(NA): x, y = X + (i % COL - (COL - 1) / 2) * 70, -255 + (i // COL) * 66; m += G(f'c{i}', x, y, f'<rect id="rc{i}" x="-26" y="-19" width="52" height="38" fill="{HOJA}" class="t" style="stroke-width:4"/><path d="M-16 -6h30M-16 5h24" class="h"/>')
# C. El texto se queda en el computador
Z = 8000
m += f'<path d="{rasgado(Z - 1300, -620, Z + 1300, 300)}" fill="{TINTA}"/>' + sombra(Z - 1200, -600, Z + 1500, 280, 44, 300, '#34466e', 3, 1)
m += f'<rect x="{Z - 560}" y="-480" width="760" height="500" rx="22" fill="{ACERO}" class="t" stroke="{PAPEL}"/><rect x="{Z - 520}" y="-440" width="680" height="420" fill="{PAPEL}" class="t"/><path d="M{Z - 660} 40h960l60 80h-1080z" fill="{ACERO}" class="t"/>' + G('cq', Z - 180, -230, cartica(330, 210))
m += G('candado', Z - 10, -130, f'<path d="M-46 -20v-44a46 46 0 0 1 92 0v44" fill="none" stroke="{TINTA}" stroke-width="20"/><rect x="-72" y="-24" width="144" height="112" rx="12" fill="{CORAL}" class="t"/><circle cy="24" r="14" fill="{TINTA}"/><path d="M0 28v26" class="t"/>')
m += G('nube', Z + 730, -300, f'<path d="M-190 90q-90 -10 -80 -90t100 -80q20 -90 120 -84t110 90q100 -10 110 80t-90 84z" fill="{HOJA}" class="t"/>' + texto(-50, 40, 'Internet', 78)) + trazo('cableA', f'M{Z + 204} -180C{Z + 290} -110 {Z + 300} -260 {Z + 380} -230', MOSTAZA, 16) + equis('noNube', Z + 680, -300, 4)
pz = lambda k: f'<div class="pz" id="z{k}">' + ''.join(f'<img id="{k}{i}" src="assets/dash/{k}{i:02d}.jpg" alt="">' for i in range(I[k]['n'])) + '</div>'
capa = f'''<style>#marco {{ position: absolute; left: {SX}px; top: {SY}px; width: {SW}px; height: {SH}px; overflow: hidden; background: #fff; border-radius: 8px; }}
.pz {{ position: absolute; left: 0; top: 0; width: {SW}px; transform-origin: 0 0; }} .pz img {{ position: absolute; left: 0; top: 0; width: {SW}px; opacity: 0; }}</style>
<div id="pant" class="clip" data-start="0" data-duration="{fuera:.3f}" data-track-index="1" data-layout-ignore><div id="marco">{pz('a')}{pz('b')}</div></div>'''
# Encuadres dentro de la pantalla, en coordenadas del dashboard (1240 x 700)
K = SW / 1240
def enc(cx, cy, z): x, y = SW / 2 - cx * K * z, SH / 2 - cy * K * z; return f'x: {min(0, max(SW - SW * z, x)):.1f}, y: {min(0, max(SH - 700 * K * z, y)):.1f}, scale: {z}'
todo, izq, der = enc(620, 350, 1), enc(330, 400, 1.75), enc(940, 385, 1.75)
def escribe(k, a, z): n = I[k]['n']; return ''.join(f'tl.set("#{k}{i}", {{ opacity: 1 }}, {a + (z - a) * i / (n - 1):.3f});' + (f'tl.set("#{k}{i - 1}", {{ opacity: 0 }}, {a + (z - a) * i / (n - 1) + .04:.3f});' if i else '') for i in range(n))
aho = T('8b') - .1; ta, za = T('8a', 'alguien') - .2, T('8a', 'residencia.') + .5; tb, zb = T('8b') + .25, T('8b', 'Responde') + .1
e.anima(f'''
tl.set("#a0", {{ opacity: 1 }}, 0); gsap.set("#za", {{ {todo} }}); gsap.set("#zb", {{ {izq} }}); gsap.set("#zb", {{ opacity: 0 }});
{escribe('a', ta, za)}
tl.to("#za", {{ {izq}, duration: .9, ease: "power3.inOut" }}, {T('8a', 'Escribimos')}); tl.to("#za", {{ {der}, duration: .8, ease: "power3.inOut" }}, {T('8a', 'El')} - .1); tl.to("#za", {{ {todo}, duration: 1, ease: "power3.inOut" }}, {T('8a', 'asigna')} + .1);
tl.set("#zb", {{ opacity: 1 }}, {aho}).set("#za", {{ opacity: 0 }}, {aho}); {escribe('b', tb, zb)}
tl.to("#zb", {{ {der}, duration: .7, ease: "power3.inOut" }}, {zb} - .25); tl.to("#zb", {{ {todo}, duration: 1, ease: "power3.inOut" }}, {T('8b', 'como')});
corta([{X}, -20, .9], {fuera}); mueve([{X}, -20, .95], {fuera}, {T('8c', 'Y')} - .1, "none"); gsap.set("#tmal, #candado, #nube", {{ opacity: 0 }}); gsap.set("#cq", {{ opacity: 1 }});
for (let i = 0; i < {NA}; i++) tl.fromTo("#c" + i, {{ opacity: 0 }}, {{ opacity: 1, duration: .08 }}, {T('8c')} + i * .005);
{json.dumps(sorted(mal))}.forEach((i, k) => tl.to("#rc" + i, {{ fill: "{CORAL}", duration: .12 }}, {T('8c', 'errores')} + k * .018)); brota("#tmal", {T('8c', 'errores')});
corta([{Z + 60}, -130, 1.0], {T('8c', 'Y')} - .1); mueve([{Z + 60}, -130, 1.06], {T('8c', 'Y')} - .1, FIN, "none"); brota("#nube", {T('8c', 'texto')} - .1); traza("#cableA", {T('8c', 'texto')}, .3); brota("#candado", {T('8c', 'nunca')}); traza("#noNube", {T('8c', 'sale')}, .35);
''')
e.suena('tic', *[ta + (za - ta) * i / 39 for i in range(40)], *[tb + (zb - tb) * i / 20 for i in range(21)]); e.suena('soplo', T('8a', 'Escribimos'), T('8a', 'El') - .2, zb - .3); e.suena('toque', T('8a', 'responde') + .5, T('8b', '«queja»'), T('8c', 'nunca')); e.suena('papel', T('8c') - .1, T('8c', 'Y') - .2); e.suena('pluma', T('8c', 'errores'), T('8c', 'sale'))
print('superan 0,50:', NA, '| errores:', MAL)
e.escribe(m, [0, 0, 1], capa=capa)
