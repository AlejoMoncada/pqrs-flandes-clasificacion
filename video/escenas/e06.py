"""Escena 6 · La apuesta y el empate. Las cifras salen de resultados/metricas*.json: promedio de las semillas completas."""
from tinta import *
R = A.parent.parent/'resultados'; lee = lambda n: json.loads((R/n).read_text())
TF, BE, LO, FS = lee('metricas.json')['B1']['macro_f1'], lee('metricas_beto.json'), lee('metricas_lora.json'), lee('metricas_fewshot.json')['promedio_semillas']['macro_f1']; GM = lee('metricas_fewshot_gemma.json')['promedio_semillas']
b, l = BE['promedio_semillas'], LO['promedio_semillas']; dif, ic = b['diferencia_vs_B1']['macro_f1'], b['diferencia_vs_B1']['ic95']
c2 = lambda v: f'{v:.2f}'.replace('.', ','); sg = lambda v: ('+' if v >= 0 else '−') + f'{abs(v):.2f}'.replace('.', ',')
e = Escena(6, extra={'6a': .3, '6b': .4}); T = e.t
m = f'<path d="M-4000 -3000H18000V3000H-4000z" fill="{PAPEL}"/>'
# A. La apuesta
m += f'<path d="{rasgado(-1000, -1700, 130, 60)}" fill="{TINTA}"/><path d="M-1500 60H1500" class="t"/><g transform="translate(-430 0)">{personaje("modelo")}<path d="M-505 -270h1010v322h-1010z" fill="{TINTA}"/></g>' + G('pB', -430, -150, f'<g transform="rotate(-2)">' + caja(-230, -80, 460, 160, MOSTAZA) + texto(0, 43, 'BETO', 128, extra='letter-spacing="6"') + '</g>')
m += G('chico', 560, -400, caja(-165, -60, 330, 240, ACERO) + '<circle cx="-62" cy="40" r="19" fill="#14213d"/><circle cx="62" cy="40" r="19" fill="#14213d"/><path d="M-40 110h80" class="t"/>') + G('pT', 560, -545, f'<g transform="rotate(3)">' + caja(-140, -48, 280, 96, CORAL) + texto(0, 26, 'TF-IDF', 72, HOJA) + '</g>')
m += G('ficha', -20, -860, f'<circle r="150" fill="{CORAL}" class="t"/><circle r="112" fill="none" stroke="{HOJA}" stroke-width="10" stroke-dasharray="34 22"/>' + texto(0, -8, 'nuestra', 58, HOJA) + texto(0, 48, 'apuesta', 58, HOJA))
# B. Barras exactas
X, Y0, H = 4500, 370, 1000; yy = lambda v: Y0 - H * v; col = [('TF-IDF', TF, CORAL, HOJA), ('BETO', b['macro_f1'], MOSTAZA, TINTA), ('LoRA', l['macro_f1'], VERDE, HOJA), ('Qwen 2.5', FS, '#7a5c8e', HOJA), ('Gemma 4', GM['macro_f1'], ACERO, TINTA)]; bx = lambda k: X - 190 + 300 * (k - 2)
m += f'<path d="M{X - 900} {Y0}H{X + 640}" class="t"/>' + ''.join(texto(bx(k), Y0 + 64, n, 60) for k, (n, *_) in enumerate(col)) + texto(X - 880, -440, 'Nota de cada modelo (macro-F1)', 60, '#b23a17', 'start') + G('ej', (bx(3) + bx(4)) / 2, yy(.53), f'<path d="M-270 22v-22h540v22" class="t" fill="none" style="stroke-width:6"/>' + texto(0, -28, 'sin entrenar, con 15 ejemplos', 44))
m += G('meta', X, yy(.7), f'<path d="M-860 0H640" stroke="{TINTA}" stroke-width="10" stroke-dasharray="34 22"/>' + texto(670, 24, 'meta 0,70', 74, ancla='start'))
m += G('f0', bx(0), Y0, f'<rect x="-120" y="{-H * TF:.0f}" width="240" height="{H * TF:.0f}" fill="none" class="t" stroke-dasharray="26 20"/>') + G('f1', bx(1), Y0, f'<rect id="fr1" x="-120" y="{-H * (TF + .08):.0f}" width="240" height="{H * (TF + .08):.0f}" fill="none" class="t" stroke-dasharray="26 20"/>') + G('mas', bx(1), yy(TF + .04) + 10, texto(0, 18, '+0,08', 84, '#b23a17'))
for k, (n, v, c, ct) in enumerate(col): m += f'<rect id="ba{k}" x="{bx(k) - 120:.0f}" y="{Y0}" width="240" height="1" fill="{c}" class="t"/>' + G(f'nb{k}', bx(k), yy(v) + 98, texto(0, 0, c2(v), 100, ct))
m += G('falta', bx(4) + 190, yy((.7 + b['macro_f1']) / 2), f'<path d="M0 {-H * (.7 - b["macro_f1"]) / 2 + 16:.0f}V{H * (.7 - b["macro_f1"]) / 2 - 16:.0f}M-24 {-H * (.7 - b["macro_f1"]) / 2 + 46:.0f}l24 -30l24 30" class="t" fill="none" stroke="{CORAL}"/>' + texto(44, 22, 'falta', 66, '#b23a17', 'start'))
# C. La diferencia, con su intervalo
C = 9000; dx = lambda v: C + 8200 * v
m += f'<path d="{rasgado(C - 1400, -250, C + 1400, 330)}" fill="{TINTA}"/>' + texto(C, -385, 'BETO menos TF-IDF', 104) + f'<path d="M{dx(-.1)} 190H{dx(.1)}" stroke="{PAPEL}" stroke-width="9"/>' + ''.join(f'<path d="M{dx(v)} 172v36" stroke="{PAPEL}" stroke-width="7"/>' + texto(dx(v), 272, '0' if v == 0 else sg(v), 56, PAPEL) for v in (-.08, -.04, 0, .04, .08))
m += f'<path d="M{C} 170V-215" stroke="{PAPEL}" stroke-width="9" stroke-dasharray="24 18"/>' + texto(C - 60, -165, 'gana TF-IDF', 54, PAPEL, 'end') + texto(C + 60, -165, 'gana BETO', 54, PAPEL, 'start')
m += G('esp', dx(.08), 40, f'<path d="M0 130V-60" stroke="{MOSTAZA}" stroke-width="11"/>' + texto(0, -84, 'esperábamos', 50, MOSTAZA)) + trazo('inter', f'M{dx(ic[0]):.0f} 40H{dx(ic[1]):.0f}', CORAL, 30) + G('pto', dx(dif), 40, f'<circle r="38" fill="{HOJA}" stroke="{CORAL}" stroke-width="14"/>')
# D. El muro
Z = 13500
m += f'<path d="M{Z - 1500} 300H{Z + 1500}" class="t"/>' + sombra(Z - 1400, 320, Z + 1500, 400, 44, 60)
for f in range(9):
    for k in range(3): m += caja(Z + 330 + 150 * k - (75 if f % 2 else 0), 206 - 92 * f, 150, 92, '#b98450', 7)
for k, (n, v, c, ct) in enumerate(col): m += G(f'em{k}', Z + [-150, 90, -300, -560, -690][k], [-150, 190, 190, -150, 190][k], f'<g transform="rotate({(4, -3, 3, -4, 2)[k]})">' + caja(-190, -80, 380, 160, c) + texto(0, 40, n, 112 if k < 3 else 84, ct) + '</g>')
m += G('preg', Z + 480, -190, texto(0, 130, '?', 420, HOJA, extra=f'stroke="{TINTA}" stroke-width="16" paint-order="stroke"'))
nop = T('6b'); gr = T('6c'); ent = T('6c', 'Entonces')
sube = lambda k, t: f'tl.to("#ba{k}", {{ attr: {{ y: {yy(col[k][1]):.0f}, height: {H * col[k][1]:.0f} }}, duration: .6, ease: "power2.out" }}, {t}); brota("#nb{k}", {t} + .45);'
e.anima(f'''
gsap.set("#ficha, #meta, #f0, #f1, #mas, [id^=nb], [id^=ba], #falta, #esp, #pto, #preg, #ej", {{ opacity: 0 }});
mueve([40, -690, .8], 0, {T('6a', 'Esperábamos')} - .1, "none"); tl.to("#pupilas", {{ x: 38, y: 26, duration: .3 }}, {T('6a', 'apuesta')}); estampa("#ficha", {T('6a', 'grande.')}); tiembla({T('6a', 'grande.')}, 10);
corta([{X + 60}, 60, .86], {T('6a', 'Esperábamos')} - .1); mueve([{X + 60}, 60, .89], {T('6a', 'Esperábamos')} - .1, {gr} - .1, "none");
aparece("#f0", {T('6a', 'ganara')} - .2); aparece("#f1", {T('6a', 'ganara')}); brota("#mas", {T('6a', 'ocho')}); aparece("#meta", {T('6a', 'llegara')}); tl.to("#fr1", {{ attr: {{ y: {-H * .7:.0f}, height: {H * .7:.0f} }}, duration: .6, ease: "power2.inOut" }}, {T('6a', 'llegara')} + .2); tl.to("#mas", {{ opacity: 0, duration: .2 }}, {T('6a', 'llegara')} + .1);
tl.to("#f1", {{ y: 700, rotation: 9, opacity: 0, duration: .6, ease: "power2.in" }}, {nop}); tl.to("#f0", {{ opacity: 0, duration: .2 }}, {T('6b', 'TF-IDF')}); tl.set("[id^=ba]", {{ opacity: 1 }}, {T('6b', 'TF-IDF')} - .2);
{sube(0, T('6b', 'TF-IDF'))} {sube(1, T('6b', 'BETO'))} {sube(2, T('6b', 'LoRA'))} aparece("#ej", {T('6b', 'generativos,')}); {sube(3, T('6b', 'cero', 3) - .1)} {sube(4, T('6b', 'cero', 4) - .1)} aparece("#falta", {T('6b', 'Ninguno')});
corta([{C}, -20, .9], {gr} - .1); mueve([{C}, -20, .97], {gr} - .1, {ent} - .1, "none"); aparece("#esp", {T('6c', 'grande')}); traza("#inter", {T('6c', 'diferencia')} - .3, .7); brota("#pto", {T('6c', 'diferencia')} - .4, .3);
[[-22, 0], [20, .5], [-12, .95], [0, 1.4]].forEach(([x, d]) => tl.to("#pto", {{ x, duration: .4, ease: "sine.inOut" }}, {T('6c', 'puede')} - .2 + d));
corta([{Z - 70}, 30, .9], {ent} - .1); mueve([{Z - 30}, 30, .96], {ent} - .1, FIN, "none");
[0, 1, 2, 3, 4].forEach(k => tl.fromTo("#em" + k, {{ x: -900 }}, {{ x: 0, duration: .55, ease: "power3.in" }}, {ent} - .05 + k * .16).to("#em" + k, {{ x: -34, duration: .16, ease: "power2.out", yoyo: true, repeat: 5 }}, {ent} + .5 + k * .16)); tiembla({ent} + .5, 9); brota("#preg", {T('6c', 'qué')} + .1);
''')
e.suena('toque', T('6a', 'ocho'), T('6b', 'TF-IDF') + .5, T('6b', 'BETO') + .5, T('6b', 'LoRA') + .5, T('6b', 'cero', 3) + .4, T('6b', 'cero', 4) + .4, *[ent + .5 + .16 * k for k in range(3)]); e.suena('sello', T('6a', 'grande.')); e.suena('soplo', T('6a', 'llegara'), nop); e.suena('papel', gr - .2, ent - .2); e.suena('pluma', T('6c', 'diferencia') - .3)
print('semillas', BE['semillas_completas'], LO['semillas_completas'], '|', c2(TF), c2(b['macro_f1']), c2(l['macro_f1']), '| dif', sg(dif), [sg(v) for v in ic])
assert ic[0] < 0 < ic[1] and dif < 0, 'El intervalo ya no cruza cero: hay que cambiar el texto de 6c'
g = GM['diferencia_vs_B1']; assert g['ic95'][0] < 0 < g['ic95'][1] and c2(GM['macro_f1']) == '0,45' and c2(FS) == '0,35', 'Cambió el resultado de los modelos generativos: revisar 6b'
e.escribe(m, [40, -690, .77], sub_arriba=[(0, T('6a', 'Esperábamos') - .1)])
