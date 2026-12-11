"""Escena 5 · Un examen justo."""
from tinta import *
e = Escena(5, extra={'5a': .3})
T = e.t
m = f'<path d="M-4000 -3000H9000V3000H-4000z" fill="{PAPEL}"/><path d="M-1400 330H1400" class="t"/>' + sombra(-1300, 350, 1400, 430, 44, 60)
sx = lambda k: 360 * (k - 2)
for k in range(5):
    m += G(f'haz{k}', sx(k), 60, ''.join(f'<g id="ct{k}_{j}"><g transform="translate({rnd.randint(-50, 50)} {-30 - 24 * j}) rotate({rnd.randint(-12, 12)})">{cartica(210, 134, HOJA, 6)}</g></g>' for j in range(5)))
    m += G(f'sobre{k}', sx(k), 170, f'<rect id="fs{k}" x="-155" y="-110" width="310" height="220" fill="{ACERO}" class="t"/><path d="M-155 -110L0 30L155 -110M-155 110L-40 0M155 110L40 0" class="f"/><circle cy="30" r="52" fill="{HOJA}" class="t"/>' + texto(0, 55, str(k + 1), 76))
    m += G(f'est{k}', sx(k), -250, caja(-120, -42, 240, 84, VERDE, 7) + texto(0, 17, 'estudia', 52, HOJA)) + G(f'res{k}', sx(k), -250, caja(-135, -48, 270, 96, CORAL, 8) + texto(0, 20, 'responde', 58, HOJA))
m += G('tit', 0, -420, texto(0, 0, 'Los tres modelos, el mismo examen', 92))
X = 4000
m += f'<path d="{rasgado(X - 1400, -1700, X + 1400, 200)}" fill="{TINTA}"/>' + sombra(X - 1300, -1600, X + 1700, 180, 44, 300, '#34466e', 3, 1) + f'<g transform="translate({X} 0)">{personaje("modelo")}</g>'
m += G('venda', X, -1000, f'<path d="M-345 -78Q0 -110 345 -78V72Q0 104 -345 72z" fill="{CORAL}" class="t"/><path d="M-300 -34Q0 -62 300 -34M-300 30Q0 58 300 30" class="h"/><path d="M330 -20l150 -80l-20 74l70 60l-190 6z" fill="{CORAL}" class="t"/>')
m += G('vista', X - 720, -700, f'<g transform="rotate(-7)">{cartica(460, 294, HOJA, 9)}' + texto(0, -176, 'carta nueva', 60, PAPEL) + '</g>')
Z = 7000
m += f'<path d="{rasgado(Z - 620, -560, Z + 620, 470)}" fill="{HOJA}" class="t" style="stroke-width:6"/>' + texto(Z, -400, 'Reglas del examen', 110) + f'<path d="M{Z - 420} -355H{Z + 420}" class="f"/>'
for j, r in enumerate(('Las mismas cartas para todos', 'Los mismos cinco grupos', 'La misma medida: macro-F1', 'Nada cambia al ver las notas')):
    y = -235 + 125 * j; m += caja(Z - 480, y - 44, 60, 60, PAPEL, 6) + trazo(f'ok{j}', f'M{Z - 468} {y - 16}l20 22l48 -62', CORAL, 13) + texto(Z - 380, y + 10, r, 66, ancla='start', mano=True)
m += G('lacre', Z + 330, 312, f'<g transform="rotate(-9)">{sello("FIJADAS", 520, 118)}</g>')
g = T('5a', 'grupos'); rot = T('5a', 'rotamos'); R = [4, 3, 2, 1, 0]
des = T('5a', 'Después'); pasos = [T('5a', 'quinto')] + [round(des + .02 + .28 * j, 3) for j in range(4)]   # el 1 alcanza a quedarse antes del corte
js = ''
for j, r in enumerate(R):
    t = pasos[j]
    for k in range(5):
        act = k == r; prev = j > 0 and k == R[j - 1]
        if j == 0 and act: js += f'brota("#res{k}", {t}); tl.to("#fs{k}", {{ fill: "{CORAL}", duration: .2 }}, {t}); tl.to("#sobre{k}, #haz{k}", {{ y: -34, duration: .25, ease: "back.out(2)" }}, {t});'
        if j > 0 and act: js += f'tl.set("#est{k}", {{ opacity: 0 }}, {t}).set("#res{k}", {{ opacity: 1, scale: 1 }}, {t}).set("#fs{k}", {{ fill: "{CORAL}" }}, {t}); tl.to("#sobre{k}, #haz{k}", {{ y: -34, duration: .18, ease: "back.out(2)" }}, {t});'
        if prev: js += f'tl.set("#res{k}", {{ opacity: 0 }}, {t}).set("#est{k}", {{ opacity: 1, scale: 1 }}, {t}).set("#fs{k}", {{ fill: "{VERDE}" }}, {t}); tl.to("#sobre{k}, #haz{k}", {{ y: 0, duration: .18 }}, {t});'
asi = T('5a', 'Así'); b = T('5b')
e.anima(f'''
gsap.set("[id^=est], [id^=res]", {{ opacity: 0 }});
brota("#tit", {T('5a', 'mismo')} - .3); mueve([0, -60, 1.0], 0, {asi} - .1, "none");
for (let j = 0; j < 5; j++) for (let k = 0; k < 5; k++) cae("#ct" + k + "_" + j, {T('5a', 'Repartimos')} + .3 + (j * 5 + k) * .065, -900, .3);
[0, 1, 2, 3].forEach(k => {{ brota("#est" + k, {T('5a', 'estudian')} + k * .12); tl.to("#fs" + k, {{ fill: "{VERDE}", duration: .2 }}, {T('5a', 'estudian')} + k * .12); }});
{js}
corta([{X - 150}, -860, 1.0], {asi} - .1); gsap.set("#vista, #lacre", {{ opacity: 0 }}); mueve([{X - 130}, -880, 1.12], {asi} - .1, {b} - .1, "none");
tl.fromTo("#venda", {{ opacity: 0, x: 900 }}, {{ opacity: 1, x: 0, duration: .4, ease: "power3.out" }}, {T('5a', 'ningún')} - .1);
tl.fromTo("#vista", {{ opacity: 0, x: -700, rotation: -20 }}, {{ opacity: 1, x: 0, rotation: 0, duration: .5, ease: "back.out(1.2)" }}, {T('5a', 'responde')}); tl.to("#venda", {{ y: 520, rotation: 8, opacity: 0, duration: .5, ease: "power2.in" }}, {T('5a', 'ya')} + .35); tl.set("#pupilas", {{ x: -44, y: 34 }}, {T('5a', 'responde')});
corta([{Z}, 35, .92], {b} - .1); mueve([{Z}, 40, .95], {b} - .1, {T('5b', 'para')}, "none");
[0, 1, 2, 3].forEach(k => traza("#ok" + k, {T('5b', 'fijamos')} + k * .22, .22)); estampa("#lacre", {T('5b', 'notas')} + .25); tiembla({T('5b', 'notas')} + .25, 12); mueve([{Z}, 35, .96], {T('5b', 'para')}, FIN, "power1.inOut");
''')
e.suena('toque', *[T('5a', 'Repartimos') + .3 + j * .13 for j in range(12)], *[T('5a', 'estudian') + .12 * k for k in range(4)], *pasos); e.suena('papel', T('5a', 'ningún') - .1, T('5a', 'responde'), T('5a', 'ya') + .3, b - .1); e.suena('pluma', T('5b', 'fijamos')); e.suena('sello', T('5b', 'notas') + .25)
e.escribe(m, [0, -60, .95])
