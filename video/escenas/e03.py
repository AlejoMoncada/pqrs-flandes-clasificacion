"""Escena 3 · Cinco pilas muy desiguales. Cada rectángulo es un registro real: 4.643 en total."""
from tinta import *
e = Escena(3, extra={'3a': .3, '3b': .5})
T = e.t
m = f'<path d="M-6000 -3000H9000V3000H-6000z" fill="{PAPEL}"/>'
# A. Los 4.643 registros: 93 columnas x 50 filas, menos 7 huecos
COL, FIL, N = 93, 50, 4643
orden = list(range(N)); rnd.shuffle(orden)
grupos = dict(canal=orden[:3231], repe=orden[3231:3290], queda=orden[3290:]); assert len(grupos['queda']) == 1353 and len(grupos['repe']) == 59
cx = lambda i: (i % COL - 46) * 20; cy = lambda i: (i // COL - 24.5) * 18 - 60
for g, c in (('queda', HOJA), ('repe', HOJA), ('canal', HOJA)):
    m += f'<path id="{g}" d="' + ''.join(f'M{cx(i) - 7:.0f} {cy(i) - 5.5:.1f}h14v11h-14z' for i in grupos[g]) + f'" fill="{c}" stroke="{TINTA}" stroke-width="1.8"/>'
m += G('n1', 0, -60, f'<path d="{rasgado(-330, -130, 330, 120)}" fill="{TINTA}"/>' + texto(0, 50, '4.643', 190, PAPEL) + texto(0, 98, 'registros, de 2018 a 2023', 40, PAPEL))
m += G('n2', 0, -60, f'<path d="{rasgado(-330, -130, 330, 120)}" fill="{CORAL}"/>' + texto(0, 50, '1.353', 190, HOJA) + texto(0, 98, 'solicitudes para trabajar', 40, HOJA))
m += G('e1', -560, -330, f'<g transform="rotate(-4)">' + caja(-300, -55, 600, 110) + texto(0, 18, 'Chat y encuesta: fuera', 54, '#b23a17') + '</g>') + G('e2', 560, 210, f'<g transform="rotate(3)">' + caja(-270, -55, 540, 110) + texto(0, 18, 'Textos repetidos: fuera', 54, '#b23a17') + '</g>')
# B. Cinco pilas a escala: 12 cartas por fila
X, B = 4000, 420
PILAS = [('Petición', 788, MOSTAZA), ('Solicitud de|información', 282, ACERO), ('Reclamo', 117, VERDE), ('Queja', 114, CORAL), ('Denuncia', 21, '#8c3b4a')]
px = lambda k: X + 360 * (k - 2)
clips = ''
m += f'<path d="M{X - 1300} {B}H{X + 1300}" class="t"/>' + sombra(X - 1250, B + 100, X + 1300, B + 130, 44, 40, op=0)
for k, (n, c, color) in enumerate(PILAS):
    alto = math.ceil(c / 12) * 11
    d = ''.join(f'M{-120 + 20 * (i % 12) + 1:.0f} {-11 * (i // 12) - 10:.0f}h18v9h-18z' for i in range(c))
    clips += f'<clipPath id="cp{k}"><rect id="sube{k}" x="-140" y="0" width="280" height="{alto + 8}"/></clipPath>'
    l = n.split('|')
    m += f'<g transform="translate({px(k)} {B - 5})"><g clip-path="url(#cp{k})"><path d="{d}" fill="{color}" stroke="{TINTA}" stroke-width="1.6"/></g>' + ''.join(texto(0, 62 + 46 * j, q, 46) for j, q in enumerate(l)) + G(f'num{k}', 0, -alto - 26, texto(0, 0, str(c), 84 if k else 110)) + '</g>'
m += G('siempre', X + 260, -228, f'<g transform="rotate(-4)">{sello("PETICIÓN", 620, 130)}</g>' ) + G('p58', X + 260, -50, texto(0, 60, '58 % de acierto', 130) + texto(0, 120, 'sin leer ninguna carta', 56, '#b23a17'))
# C. Macro-F1: cada tipo vale lo mismo
Z = 8000
m += f'<path d="{rasgado(Z - 1300, -900, Z + 1300, 170)}" fill="{TINTA}"/>' + sombra(Z - 1200, -880, Z + 1500, 150, 44, 230, '#34466e', 3, 1)
for k, (n, c, color) in enumerate(PILAS):
    l = n.split('|'); h = max(26, 560 * c / 788)
    m += f'<g transform="translate({Z + 340 * (k - 2)} 0)"><rect id="bloque{k}" x="-140" y="{60 - h:.0f}" width="280" height="{h:.0f}" fill="{color}" class="t" stroke="{PAPEL}"/>' + G(f'quinto{k}', 0, -90, texto(0, 34, '1/5', 120, HOJA)) + ''.join(texto(0, 118 + 44 * j - (0 if len(l) == 1 else 12), q, 44, PAPEL) for j, q in enumerate(l)) + '</g>'
m += G('tit', Z, -560, texto(0, 0, 'macro-F1', 170, PAPEL))
m += G('regla', Z, 265, f'<path d="M-600 0H600M-600 -34v68M600 -34v68" class="t" style="stroke-width:12"/>' + ''.join(f'<path d="M{-600 + 120 * j} -18v36" class="f"/>' for j in range(1, 10)) + texto(-690, 26, '0', 92) + texto(690, 26, '1', 92)) + G('punto', Z - 600, 265, f'<circle r="26" fill="{CORAL}" class="t"/>')
hoy = T('3b')
e.anima(f'''
tl.fromTo("#queda, #repe, #canal", {{ opacity: 0 }}, {{ opacity: 1, duration: .5 }}, .15); mueve([0, -60, 1.0], 0, {T('3a', 'Dejamos')}, "none");
estampa("#n1", {T('3a', 'cuatro')} + .1); tiembla({T('3a', 'cuatro')} + .1, 8); tl.to("#n1", {{ opacity: 0, scale: .8, transformOrigin: "50% 50%", duration: .25 }}, {T('3a', 'Dejamos')});
brota("#e1", {T('3a', 'solo')}); tl.to("#canal", {{ y: 1500, rotation: 5, transformOrigin: "50% 50%", duration: 1.5, ease: "power2.in" }}, {T('3a', 'formulario')});
brota("#e2", {T('3a', 'quitamos')}); tl.to("#repe", {{ fill: "{CORAL}", duration: .2 }}, {T('3a', 'quitamos')} + .1).to("#repe", {{ y: 1500, duration: 1, ease: "power2.in" }}, {T('3a', 'repetidos')});
tl.to("#e1, #e2", {{ opacity: 0, duration: .2 }}, {T('3a', 'Quedaron')} - .1); estampa("#n2", {T('3a', 'mil', 1)} + .1); tiembla({T('3a', 'mil', 1)} + .1, 8);
mueve([0, -60, 1.1], {T('3a', 'Dejamos')}, {hoy} - .1, "power1.inOut");
corta([{X}, 0, .98], {hoy} - .1); gsap.set("#siempre, #p58", {{ opacity: 0 }});
[0, 1, 2, 3, 4].forEach(k => {{ const r = document.querySelector("#sube" + k), h = +r.getAttribute("height"); tl.fromTo(r, {{ attr: {{ y: 0 }} }}, {{ attr: {{ y: -h }}, duration: .5 + 1.5 * h / 730, ease: "power2.out" }}, {hoy} + .25 + k * .22); }});
gsap.set("#num0, #num1, #num2, #num3, #num4", {{ opacity: 0 }});
aparece("#num0", {T('3b', 'setecientas')}, .2); ["#num1", "#num2", "#num3"].forEach((q, k) => aparece(q, {T('3b', 'setecientas')} + .5 + .15 * k, .2)); aparece("#num4", {T('3b', 'veintiuna')}, .2);
mueve([{X}, 0, 1.0], {hoy} - .1, {T('3b', 'apenas')} - .1, "none"); mueve([{px(4)}, {B - 40}, 2.7], {T('3b', 'apenas')} - .1, {T('3b', 'veintiuna')} + .25, "power3.inOut"); mueve([{px(4)}, {B - 40}, 2.85], {T('3b', 'veintiuna')} + .25, {T('3c')} - .1, "none");
corta([{X}, -10, .98], {T('3c')} - .1); tl.to("#num1, #num2, #num3, #num4", {{ opacity: 0, duration: .01 }}, {T('3c')} - .1);
estampa("#siempre", {T('3c', '«petición»')}); tiembla({T('3c', '«petición»')}, 10); brota("#p58", {T('3c', 'cincuenta')}); mueve([{X}, 12, 1.0], {T('3c')} - .1, {T('3c', 'Por')} - .1, "none");
corta([{Z}, -230, .95], {T('3c', 'Por')} - .1); gsap.set("#tit, #regla, #punto", {{ opacity: 0 }}); gsap.set("#quinto0, #quinto1, #quinto2, #quinto3, #quinto4", {{ opacity: 0 }});
brota("#tit", {T('3c', 'macro')}); [0, 1, 2, 3, 4].forEach(k => {{ tl.to("#bloque" + k, {{ attr: {{ y: -210, height: 270 }}, duration: .7, ease: "power3.inOut" }}, {T('3c', 'cada')} - .1 + .05 * k); brota("#quinto" + k, {T('3c', 'mismo')} - .1 + .07 * k, .25); }});
mueve([{Z}, -190, .95], {T('3c', 'Por')} - .1, {T('3c', 'pocas')}, "none"); mueve([{Z}, -165, .82], {T('3c', 'pocas')}, {T('3c', 'Va')} + .2, "power2.inOut");
brota("#regla", {T('3c', 'Va')} - .1, .3); aparece("#punto", {T('3c', 'cero')}, .1); tl.to("#punto", {{ x: 1200, duration: {max(.5, e.fin('3c') - T('3c', 'cero')):.2f}, ease: "power2.inOut" }}, {T('3c', 'cero')} + .1);
''')
e.suena('sello', T('3a', 'cuatro') + .1, T('3a', 'mil', 1) + .1, T('3c', '«petición»')); e.suena('papel', T('3a', 'solo'), T('3a', 'quitamos'), T('3c', 'macro')); e.suena('soplo', T('3a', 'formulario') + .4, T('3b', 'apenas') - .2, hoy, T('3c', 'cada') - .2)
e.suena('toque', T('3b', 'setecientas'), T('3b', 'veintiuna'), *[T('3c', 'mismo') - .05 + .07 * k for k in range(5)])
e.escribe(m, [0, -60, .95], defs=clips, sub_arriba=[(hoy - .2, T('3b', 'apenas') - .6), (T('3c') - .2, T('3c', 'Por') - .05)])
