"""Escena 2 · La ventanilla."""
from tinta import *
e = Escena(2, extra={'2a': .25})
NOMBRES = ['Sebastián', 'Noel', 'Edgar', 'Alejandro']
TIPOS = [('Petición', MOSTAZA), ('Solicitud de|información', ACERO), ('Queja', CORAL), ('Reclamo', VERDE), ('Denuncia', '#8c3b4a')]
m = ''
# A. El equipo
m += f'<path d="{rasgado(-1150, -300, 1150, 130)}" fill="{TINTA}"/>' + sombra(-1080, -280, 1250, 110, 34, 110, '#34466e', 3, 1)
for k, (n, r) in enumerate(zip(NOMBRES, (-4, 3, -2, 4))):
    m += G(f'nom{k}', -690 + 460 * k, -85, f'<g transform="rotate({r})">' + caja(-195, -105, 390, 210) + f'<circle cy="-78" r="15" fill="{CORAL}" class="t" style="stroke-width:5"/>' + texto(0, 42, n, 88, mano=True) + '</g>')
m += G('curso', 0, 265, texto(0, 0, 'Proyecto final · Modelos de lenguaje', 74) + texto(0, 70, 'Maestría en Inteligencia Artificial · Universidad de La Sabana', 44, '#b23a17'))
# B. La alcaldía
Y = 1900
col = ''.join(caja(x, Y - 190, 62, 400, PAPEL) + f'<path d="M{x + 20} {Y - 170}v360M{x + 42} {Y - 170}v360" class="h"/>' for x in (-470, -270, 208, 408))
m += f'<circle cx="330" cy="{Y - 330}" r="430" fill="{MOSTAZA}"/><path d="M-1800 {Y + 260}H1800" class="t"/>' + sombra(-1700, Y + 285, 1800, Y + 370, 44, 60)
m += ''.join(f'<path d="M{x} {Y + 258}v-150" class="t" style="stroke-width:16"/><path d="M{x} {Y - 190}q130 60 96 190q-20 110 -96 110t-96 -110q-34 -130 96 -190z" fill="{VERDE}" class="t"/>' + sombra(x + 10, Y - 90, x + 95, Y + 70, 18, 26) for x in (-800, 830))
m += caja(-560, Y - 210, 1120, 430, '#e9d7b5') + col + f'<path d="M-640 {Y - 290}L0 {Y - 520}L640 {Y - 290}z" fill="{PAPEL}" class="t"/>' + caja(-620, Y - 290, 1240, 84, PAPEL) + texto(0, Y - 228, 'ALCALDÍA DE FLANDES', 62, extra='letter-spacing="5"')
m += f'<path d="M0 {Y - 520}v-190" class="t"/><g id="bandera"><path d="M4 {Y - 706}h170v44h-170z" fill="#f2c230"/><path d="M4 {Y - 662}h170v24h-170z" fill="#24408e"/><path d="M4 {Y - 638}h170v24h-170z" fill="#c8362e"/><path d="M4 {Y - 706}h170v92h-170z" fill="none" class="t" style="stroke-width:6"/></g>'
m += caja(-150, Y - 170, 300, 250, TINTA) + f'<path d="M-70 {Y + 80}q0 -110 70 -114q70 4 70 114z" fill="{VERDE}"/><circle cy="{Y - 66}" r="38" fill="{PIEL}"/><path d="M-40 {Y - 66}q4 -46 40 -46t40 46q-34 -8 -44 -24q-10 18 -36 24z" fill="#0c1426"/><path d="M0 {Y - 170}v250M-150 {Y - 45}h300" class="t" style="stroke-width:6"/>' + ''.join(caja(-640 - 30 * j, Y + 180 + 27 * j, 1280 + 60 * j, 30, PAPEL) for j in range(3))
# C. La persona lee
X = 4000
m += f'<circle cx="{X + 30}" cy="-600" r="430" fill="{MOSTAZA}"/>' + sombra(X - 190, -960, X + 420, -280, 34, 150)
m += G('robot', X - 1130, 0, f'<path d="{rasgado(-400, -1560, 400, 40)}" fill="{TINTA}"/>' + personaje('modelo'))
m += f'<g transform="translate({X} 0)">{personaje("persona")}</g>' + caja(X - 780, -200, 1640, 500, '#b98450') + f'<path d="M{X - 780} -140h1640" class="f"/>' + sombra(X - 700, -110, X + 860, 290, 60, 30, op=.3)
m += ''.join(f'<g transform="translate({X + 600 + rnd.uniform(-14, 14):.0f} {-215 - 17 * j}) rotate({rnd.uniform(-3, 3):.1f})">' + caja(-150, -12, 300, 24, HOJA, 6) + '</g>' for j in range(16))
m += G('hojaP', X, -175, f'<g transform="scale(.5)"><g id="actual">{carta()}</g>{personaje("manos")}</g>')
for j, (t, y) in enumerate((('Responder al ciudadano', -900), ('Reemplazar personas', -770))):
    m += G(f'no{j}', X - 560, y, f'<g transform="rotate({-2 + 4 * j})">' + caja(-235, -50, 470, 100) + texto(0, 17, t, 47) + trazo(f'tacha{j}', 'M-215 14L212 -16', CORAL, 15) + '</g>')
m += G('globo', X - 520, -560, f'<path d="M-200 -110h400q30 0 30 30v150q0 30 -30 30h-300l-130 74l36 -80q-36 -4 -36 -34v-140q0 -30 30 -30z" fill="{HOJA}" class="t"/>' + texto(0, 35, '¿Queja?', 108, CORAL))
# D. Las puertas
Z = 7000
m += f'<path d="{rasgado(Z - 1500, -760, Z + 1500, 330)}" fill="{TINTA}"/>' + sombra(Z - 1300, -740, Z + 1600, 300, 46, 260, '#34466e', 3, 1) + f'<path d="M{Z - 1700} 330H{Z + 1700}v420H{Z - 1700}z" fill="{PAPEL}" class="t"/>'
for k, (n, c) in enumerate(TIPOS):
    x = Z + 400 * (k - 2); l = n.split('|')
    m += caja(x - 130, -190, 260, 520, '#0c1426') + G(f'hoja{k}', x - 130, 0, caja(0, -190, 260, 520, c) + '<path d="M36 -150h188v190h-188zM36 80h188v210h-188z" class="f"/><circle cx="226" cy="76" r="13" fill="#f6ecd9" class="f"/>')
    m += G(f'tipo{k}', x, -335, caja(-178, -84, 356, 168) + ''.join(texto(0, (22 if len(l) == 1 else -12 + 58 * j), q, 64 if len(l) == 1 else 54) for j, q in enumerate(l)))
m += trazo('ruta', f'M{Z - 1300} 450C{Z - 900} 370 {Z - 560} 500 {Z - 240} 440S{Z - 10} 430 {Z} 350', CORAL, 10, 'opacity=".9"')
m += G('viaja', Z - 1300, 450, cartica(190, 122))

T = e.t
nt = [T('2a', n) for n in NOMBRES]; bt = [T('2b', p) for p in ('petición', 'solicitud', 'queja', 'reclamo', 'denuncia')]; bt[1] = T('2b', 'solicitud', 1)
puertas = T('2b', 'tipo'); sigue = T('2b', 'ese'); dos = T('2c')
e.anima(f'''
{nt}.forEach((t, k) => {{ cae("#nom" + k, t + .12); }});
aparece("#curso", {T('2a', 'Este')}); mueve([0, 30, 1.0], 0, {T('2a', 'trabajamos')} - .1, "none");
mueve([0, {Y - 190}, .98], {T('2a', 'trabajamos')} - .1, {T('2a', 'datos')} + .3, "power3.inOut"); mueve([0, {Y - 180}, 1.06], {T('2a', 'datos')} + .3, {e.fin('2a')} - .15, "none");
tl.fromTo("#bandera", {{ skewY: -5, transformOrigin: "0% 50%" }}, {{ skewY: 6, duration: .7, ease: "sine.inOut", yoyo: true, repeat: {int(e.fin('2a') // .7)} }}, 0);
mueve([0, {Y - 45}, 6.2], {e.fin('2a')} - .15, {T('2b')} - .05, "power3.in");
corta([{X}, -470, 1.02], {T('2b')} - .05); mueve([{X}, -480, 1.14], {T('2b')} - .05, {puertas} - .15, "none");
tl.set("#robot", {{ y: 1700 }}, 0);
tl.to("#pupP", {{ x: -10, y: 11, duration: .25 }}, {T('2b')}).to("#pupP", {{ x: 10, y: 12, duration: .6, ease: "sine.inOut" }}, {T('2b', 'lee')}).to("#pupP", {{ x: -8, y: 12, duration: .5, ease: "sine.inOut" }}, {T('2b', 'solicitud')});
corta([{Z}, -120, .98], {puertas} - .15); mueve([{Z}, -60, .93], {puertas} - .15, {sigue} - .2, "none");
{bt}.forEach((t, k) => cae("#tipo" + k, t + .1, -420, .26));
tl.set("#viaja", {{ opacity: 0 }}, 0).set("#viaja", {{ opacity: 1 }}, {sigue} - .1);
mueve([{Z - 180}, 120, .95], {sigue} - .2, {T('2b', 'camino')}, "power2.inOut"); traza("#ruta", {sigue} - .1, {T('2b', 'caso') - sigue:.2f}, "none");
const ruta = document.querySelector("#ruta"), largo = ruta.getTotalLength(), pasos = 24, de = {sigue} - .1, dur = {T('2b', 'caso') - sigue:.2f};
for (let i = 1; i <= pasos; i++) {{ const p = ruta.getPointAtLength(largo * i / pasos); tl.to("#viaja", {{ x: p.x - {Z - 1300}, y: p.y - 450, rotation: 7 * Math.sin(i * .9), duration: dur / pasos, ease: "none" }}, de + (i - 1) * dur / pasos); }}
tl.to("#hoja2", {{ scaleX: .16, skewY: 5, transformOrigin: "0% 50%", duration: .4, ease: "power2.inOut" }}, {T('2b', 'sigue')} - .1);
tl.to("#viaja", {{ y: "-=170", scale: .55, transformOrigin: "50% 50%", duration: .35, ease: "power2.in" }}, de + dur + .02).to("#viaja", {{ opacity: 0, duration: .12 }}, de + dur + .3).to("#hoja2", {{ scaleX: 1, skewY: 0, duration: .18, ease: "power3.in" }}, de + dur + .42);
corta([{X}, -490, 1.05], {dos} - .1); mueve([{X - 560}, -585, .87], {T('2c', 'si')}, {T('2c', 'puede')}, "power2.inOut");
tl.to("#robot", {{ y: 0, duration: .55, ease: "back.out(1.2)" }}, {T('2c', 'modelo')} - .25).to("#pupilas", {{ x: 40, y: 22, duration: .25 }}, {T('2c', 'puede')}); tl.to("#pupP", {{ x: -15, y: 0, duration: .2 }}, {T('2c', 'puede')});
brota("#globo", {T('2c', 'proponer')} - .05); tl.to("#globo", {{ opacity: 0, duration: .15 }}, {T('2c', 'No')} - .1);
brota("#no0", {T('2c', 'No')}); traza("#tacha0", {T('2c', 'ciudadano')}, .25); brota("#no1", {T('2c', 'ni')}); traza("#tacha1", {T('2c', 'nadie')} - .1, .25);
mueve([{X - 1130}, -985, 1.75], {T('2c', 'Lee')} - .35, {T('2c', 'Lee')} + .05, "power3.inOut");
tl.to("#pupilas", {{ x: -30, y: 36, duration: .12 }}, {T('2c', 'Lee')} - .1).to("#pupilas", {{ x: 34, y: 36, duration: .4, ease: "sine.inOut" }}, {T('2c', 'Lee')} + .05);
corta([{X - 620}, -640, 1.5], {T('2c', 'propone')} - .02); tl.set(["#no0", "#no1"], {{ opacity: 0 }}, {T('2c', 'propone')} - .03); tl.fromTo("#globo", {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: .3, ease: "back.out(1.8)", immediateRender: false }}, {T('2c', 'propone')});
mueve([{X - 1130}, -575, 2.3], {T('2c', 'dice')} - .1, {T('2c', 'qué')} + .1, "power3.inOut"); mueve([{X - 1130}, -575, 2.45], {T('2c', 'qué')} + .1, FIN, "none");
gsap.set("#aguja", {{ svgOrigin: "230 -590", rotation: 0 }}); tl.set("#globo", {{ opacity: 0 }}, {T('2c', 'qué')}); tl.to("#aguja", {{ rotation: 135, duration: 1.2, ease: "elastic.out(1, .5)" }}, {T('2c', 'seguro')});
''')
e.suena('toque', *[t + .12 for t in nt], *[t + .1 for t in bt]); e.suena('soplo', T('2a', 'trabajamos') - .2, e.fin('2a') - .4, T('2c', 'dice') - .3); e.suena('papel', sigue, T('2c', 'modelo') - .2, T('2c', 'proponer')); e.suena('pluma', T('2c', 'ciudadano') - .15, T('2c', 'nadie') - .25)
e.suena('tic', *[T('2c', 'seguro') + .08 * j for j in range(6)])
e.escribe(m, [0, 0, .94])
