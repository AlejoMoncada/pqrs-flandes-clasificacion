"""Escena 10 · De vuelta a la primera carta."""
from tinta import *
e = Escena(10, inicio=.5, cola=3.2, extra={'10a': .35, '10b': .45}); T = e.t
m = f'<path d="M-4000 -3000H18000V3000H-4000z" fill="{PAPEL}"/>'
# A. La recomendación
placa = lambda t, c, ct=HOJA, w=330: caja(-w / 2, -56, w, 112, c) + texto(0, 30, t, 84, ct)
m += f'<path d="{rasgado(-1400, -330, 1400, 330)}" fill="{TINTA}"/>' + sombra(-1300, -310, 1600, 310, 44, 250, '#34466e', 3, 1)
m += G('tA', 0, -400, texto(0, 0, '¿Qué le recomendamos a la alcaldía?', 96))
pc = lambda x: f'<rect x="{x - 190}" y="-150" width="380" height="250" rx="14" fill="{ACERO}" class="t"/><rect x="{x - 160}" y="-122" width="320" height="194" fill="{PAPEL}" class="t" style="stroke-width:6"/><path d="M{x - 240} 112h480l34 44h-548z" fill="{ACERO}" class="t"/>'
m += G('ladoA', -480, 20, pc(0) + f'<g transform="translate(0 -25)">{placa("TF-IDF", CORAL, w=290)}</g>' + texto(0, 235, 'un computador común', 60, HOJA))
m += G('ladoB', 430, 20, pc(0) + f'<g transform="translate(0 -25)">{placa("BETO", MOSTAZA, TINTA, 260)}</g>' + texto(60, 235, 'también tarjeta gráfica', 60, HOJA) + f'<g transform="translate(395 10)"><rect x="-110" y="-120" width="220" height="240" rx="10" fill="{VERDE}" class="t"/>' + ''.join(f'<circle cy="{y}" r="46" fill="{PAPEL}" class="t"/><path d="M-30 {y}h60M0 {y - 30}v60" class="f"/>' for y in (-58, 58)) + '</g>')
m += trazo('elige', 'M-800 30C-800 -230 -160 -250 -150 20S-780 320 -800 30', MOSTAZA, 16) + G('casi', -20, -20, texto(0, 20, '≈', 190, PAPEL))
# B. Propone y decide
X = 4500
m += f'<path d="{rasgado(X - 1150, -1700, X - 130, 60)}" fill="{TINTA}"/><path d="M{X - 1500} 60H{X + 1500}" class="t"/><g transform="translate({X - 620} 0)">{personaje("modelo")}<path d="M-480 -270h960v322h-960z" fill="{TINTA}"/></g><circle cx="{X + 560}" cy="-620" r="420" fill="{MOSTAZA}"/>' + f'<g transform="translate({X + 530} 0)">{personaje("persona")}</g>' + caja(X + 40, -200, 1300, 620, '#b98450') + f'<path d="M{X + 40} -140h1300" class="f"/>'
m += G('prop', X - 620, -130, f'<g transform="rotate(-2)">' + caja(-200, -62, 400, 124) + texto(0, 32, 'propone', 92) + '</g>') + G('deci', X + 530, -70, f'<g transform="rotate(2)">' + caja(-200, -62, 400, 124) + texto(0, 32, 'decide', 92) + '</g>')
m += G('solo', X - 620, -1290, f'<g transform="rotate(-3)">' + caja(-330, -60, 660, 120) + texto(0, 28, 'Sin supervisión', 84) + trazo('tachaS', 'M-300 22L300 -22', CORAL, 20) + '</g>')
# C. Revisar los sellos
Y = 9000
m += f'<path d="{rasgado(Y - 1400, -420, Y + 1400, 380)}" fill="{TINTA}"/>' + sombra(Y - 1300, -400, Y + 1600, 360, 44, 250, '#34466e', 3, 1)
for k, (t, c, an) in enumerate((('QUEJA', CORAL, 430), ('RECLAMO', VERDE, 600))): m += f'<g transform="translate({Y - 420 + 840 * k} -20) scale(.82)">' + caja(-440, -290, 880, 580) + '<path d="M-370 -220h190M-370 -130H370M-370 -50H310M-370 30H370" stroke="#14213d" stroke-width="13" opacity=".45" stroke-linecap="round"/>' + f'<g transform="translate(60 165) rotate({-7 + 12 * k})">{sello(t, an, 112, c)}</g></g>'
m += G('local', Y, -335, caja(-560, -52, 1120, 104) + texto(0, 26, 'modelo abierto, en equipos propios', 64))
m += G('mini', Y, -335, caja(-720, -52, 1440, 104) + texto(0, 26, 'Ministral 3 (8B): empata · 0,65 s por solicitud', 60))
m += G('lupa', Y - 370, 115, f'<path d="M150 150L300 300" class="t" style="stroke-width:64"/><path d="M155 155L296 296" stroke="{MOSTAZA}" stroke-width="40" stroke-linecap="round"/><circle r="225" fill="{PAPEL}" opacity=".16"/><circle r="225" fill="none" stroke="{TINTA}" stroke-width="50"/><circle r="225" fill="none" stroke="{MOSTAZA}" stroke-width="28"/>')
# D. La carta del comienzo
Z = 13500
m += f'<path d="M{Z - 1800} -1600H{Z + 1800}V1600H{Z - 1800}z" fill="{PAPEL}"/><circle cx="{Z + 30}" cy="-600" r="430" fill="{MOSTAZA}"/>' + sombra(Z - 190, -960, Z + 420, -280, 34, 150) + f'<g transform="translate({Z} 0)">{personaje("persona")}</g>' + caja(Z - 1500, -200, 3000, 1100, '#b98450') + f'<path d="M{Z - 1500} -140h3000" class="f"/>' + sombra(Z - 1400, -110, Z + 1500, 500, 70, 40, op=.25)
m += G('hojaZ', Z, -175, f'<g transform="scale(.5)">{carta(True)}' + G('tapa', 230, 222, f'<g transform="rotate(-5)"><rect x="-225" y="-84" width="450" height="168" fill="{HOJA}" stroke="{TINTA}" stroke-width="6"/></g>') + G('denu', 225, 222, f'<g transform="rotate(-6)">{sello("DENUNCIA", 436, 78, VERDE)}</g>') + personaje('manos') + '</g>')
dudo = T('10c', 'dudó,'); per = T('10c', 'persona'); era = T('10c', 'denuncia.'); av = T('10c', 'veces,') - .25
a, b, c = T('10a', 'proponga,') - .4, T('10b'), T('10b', 'antes') - .2
credito = f'<div id="cred" class="clip" data-start="{e.total - 2.6:.3f}" data-duration="2.6" data-track-index="3"><p class="sub" id="crp" style="bottom:14px"><span style="font-size:27px;line-height:1.3;padding:8px 24px 10px">Sebastián · Noel · Edgar · Alejandro<br>Datos: Alcaldía de Flandes, datos.gov.co (gb9w-jt96)<br>La voz de Alejandro se generó con una réplica autorizada</span></p></div>'
e.anima(f'''
gsap.set("#ladoA, #ladoB, #casi, #prop, #deci, #solo, #tapa, #denu, #local", {{ opacity: 0 }});
mueve([0, -40, .95], 0, {a} - .1, "none"); brota("#tA", .25); brota("#ladoA", {T('10a', 'Empezar')}); brota("#ladoB", {T('10a', 'nuestra')}); brota("#casi", {T('10a', 'superó')}); traza("#elige", {T('10a', 'no')}, .8);
corta([{X}, -560, .78], {a} - .1); mueve([{X}, -560, .82], {a} - .1, {b} - .1, "none"); brota("#prop", {T('10a', 'proponga')} - .1); tl.to("#pupilas", {{ x: 36, y: 10, duration: .3 }}, {T('10a', 'proponga')}); tl.to("#pupP", {{ x: -12, y: 4, duration: .3 }}, {T('10a', 'persona')}); brota("#deci", {T('10a', 'decida')});
mueve([{X - 620}, -960, 1.12], {b} - .1, {T('10b', 'trabajar')}, "power2.inOut"); brota("#solo", {T('10b', 'sin')} - .1); traza("#tachaS", {T('10b', 'supervisión.')} + .25, .3); mueve([{X - 620}, -960, 1.16], {T('10b', 'trabajar')}, {c} - .1, "none");
corta([{Y}, -10, .9], {c} - .1); mueve([{Y}, 0, .97], {c} - .1, {T('10c')} - .15, "none"); tl.fromTo("#lupa", {{ x: -900, y: 500 }}, {{ x: 0, y: 0, duration: .8, ease: "power2.out" }}, {T('10b', 'revisar')} - .5).to("#lupa", {{ x: 840, duration: 1.1, ease: "power2.inOut" }}, {T('10b', 'poniendo')} - .2);
brota("#local", {T('10b', 'abierto,')}); tl.to("#local", {{ opacity: 0, duration: .2 }}, {T('10b', 'grande', 1)} - .25); brota("#mini", {T('10b', 'grande', 1)}); corta([{Z}, -165, 1.75], {T('10c')} - .15); mueve([{Z}, -165, 1.6], {T('10c')} - .15, {per} - .5, "none"); mueve([{Z}, -420, 1.02], {per} - .5, {per} + .3, "power3.inOut");
tl.to("#pupP", {{ x: -10, y: 11, duration: .25 }}, {per}).to("#pupP", {{ x: 10, y: 12, duration: .6, ease: "sine.inOut" }}, {T('10c', 'leyó.')} - .2);
mueve([{Z + 60}, -110, 2.5], {era} - .95, {era} - .1, "power3.inOut"); aparece("#tapa", {era} - .5, .15); estampa("#denu", {era} + .5); tiembla({era} + .5, 12);
mueve([{Z}, -385, .93], {av} - .1, {av} + 1.1, "power3.inOut"); mueve([{Z}, -380, .98], {av} + 1.1, FIN, "none"); tl.to("#pupP", {{ x: 0, y: 0, duration: .3 }}, {T('10c', 'cuándo')}); 
tl.fromTo("#crp", {{ opacity: 0 }}, {{ opacity: 1, duration: .4 }}, {e.total - 2.6});
''')
e.suena('toque', T('10a', 'Empezar'), T('10a', 'nuestra'), T('10a', 'proponga'), T('10a', 'decida')); e.suena('pluma', T('10a', 'no'), T('10b', 'supervisión.') + .25); e.suena('sello', era + .5); e.suena('papel', a - .2, c - .2, era - .5); e.suena('soplo', T('10b', 'revisar') - .5, per - .5, av)
e.escribe(m, [0, -40, .9], capa=credito, sub_arriba=[(a - .1, b - .1), (T('10c') - .2, av)])
