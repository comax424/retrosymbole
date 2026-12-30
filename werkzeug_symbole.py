"""Farbige Fassungen der einfarbigen Werkzeug- und Statussymbole, die installierte Programme benutzen."""
from menue import *
EXTRA = {}
def ic(*names):
    def f(fn):
        for n in names: EXTRA[n] = fn
        return fn
    return f
def put(fn, *names): ic(*names)(fn)
def check(i, x=31, y=32, k=1):
    with at(i, x, y, k): i.shape('M-24,2L-15,-7L-6,3L16,-22L25,-13L-6,22Z', GREEN); i.line('M-21,2L-15,-4L-6,6L16,-18', '#fff', 1.6, .7)
def cross(i, x=31, y=32, k=1):
    with at(i, x, y, k): i.shape('M-20,-12L-12,-20L0,-8L12,-20L20,-12L8,0L20,12L12,20L0,8L-12,20L-20,12L-8,0Z', RED); i.line('M-17,-12L-12,-17L0,-5L12,-17', '#fff', 1.6, .7)
def plus(i, x=46, y=46, k=.8, c=GREEN):
    with at(i, x, y, k): i.shape('M-5,-16H5V-5H16V5H5V16H-5V5H-16V-5H-5Z', c); i.line('M-3,-13V-3H-13', '#fff', 1.4, .7)
def minus(i, x=46, y=46, k=.8):
    with at(i, x, y, k): i.shape(box(-16, -5, 32, 10), RED); i.line('M-13,-2.5H13', '#fff', 1.4, .7)
def arrow(i, x, y, r, k=1, c=TEAL):
    with at(i, x, y, k, r): i.shape('M-22,-7H2V-19L24,0L2,19V7H-22Z', c); i.line('M-19,-4.5H4.5V-13L20,0', '#fff', 1.6, .7)
def tri(i, r, k=1, x=31, y=32):
    with at(i, x, y, k, r): i.shape('M-10,-20L16,0L-10,20Z', TEAL); i.line('M-7.5,-15V12M-7.5,-15L11,0', '#fff', 1.6, .65)
def lock(i, op=False, x=0, y=0, k=1):
    with at(i, x, y, k):
        s = 'M18,29V18A13,13 0 0 1 44,18V29' if not op else 'M44,29V18A13,13 0 0 1 64,14'
        if op: s = 'M18,29V14A12,12 0 0 1 41,11V16'
        i.line(s, INK, 9); i.line(s, '#c3c7cd', 6); i.line(s, '#fff', 1.4, .8); i.shape(box(9, 28, 44, 30), GOLD); i.line('M11.5,30.5H50', '#fff', 1.4, .8); i.fill(circ(31, 40, 4), INK); i.fill('M29.4,41H32.6L34,51H28Z', INK)
def person(i, c=BLUE, x=0, y=0, k=1):
    with at(i, x, y, k): i.shape('M6,60Q6,37 24,35H38Q56,37 56,60Z', c); i.shape('M24,34H38V40Q31,46 24,40Z', SKIN, 1.1, False); i.shape(ell(31, 20, 13, 16), SKIN, ball=True); i.shape('M17,20Q15,2 31,2Q47,2 45,20Q42,11 31,12Q20,11 17,20Z', WOOD, 1.2, False)
def flag(c):
    def f(i): i.shape(rr(10, 4, 5, 57, 2), WOOD, 1.2, dir=(0, 0, 1, 0)); i.shape('M15,8Q26,2 36,9Q46,15 57,8V36Q46,43 36,37Q26,30 15,36Z', c, dir=(0, 0, 1, .4)); i.line('M17,10.5Q26,5 36,11.5', '#fff', 1.5, .7)
    return f
for n, c in dict(blue=BLUE, green=GREEN, red=RED, yellow=GOLD, black=DARK).items(): put(flag(c), 'flag-'+n)
# Pfeilspitzen und Pfeile
for r, ns in ((0, ('pan-end',)), (90, ('pan-down',)), (180, ('pan-start', 'pan-end-symbolic-rtl')), (270, ('pan-up',))): put(lambda i, r=r: tri(i, r), *ns)
put(lambda i: arrow(i, 31, 32, 270), 'draw-arrow-up'); put(lambda i: arrow(i, 31, 32, 90), 'draw-arrow-down'); put(lambda i: arrow(i, 31, 32, 180), 'draw-arrow-back')
put(lambda i: (arrow(i, 16, 32, 180, .62), arrow(i, 46, 32, 0, .62)), 'transform-move-horizontal')
put(lambda i: (arrow(i, 31, 16, 270, .62), arrow(i, 31, 47, 90, .62)), 'transform-move-vertical', 'zoom-fit-height')
put(lambda i: check(i), 'object-select', 'emblem-ok', 'emblem-default')
put(lambda i: cross(i), 'edit-delete-remove-x')
@ic('checkbox-checked')
def _(i): i.shape(box(8, 12, 44, 44), PAPER); check(i, 34, 28, .95)
@ic('checkbox-mixed')
def _(i): i.shape(box(8, 12, 44, 44), PAPER); i.shape(box(16, 30, 28, 8), TEAL, 1.2, False)
put(lambda i: lock(i), 'changes-prevent', 'emblem-encrypted-locked', 'document-encrypted', 'network-wireless-encrypted', 'channel-secure')
put(lambda i: lock(i, True), 'changes-allow', 'emblem-encrypted-unlocked', 'channel-insecure')
@ic('find-location')
def _(i): i.line('M31,3V61M2,32H60', INK, 4.4); i.line('M31,4V60M3,32H59', '#a4aab2', 2); i.line(circ(31, 32, 19), INK, 7); i.line(circ(31, 32, 19), '#e0281a', 4); i.shape(circ(31, 32, 5), RED, 1.2, False, ball=True)
@ic('view-grid')
def _(i): [i.shape(box(5+a*19, 6+b*19, 14, 14), c) for a in range(3) for b, c in enumerate((BLUE, GREEN, GOLD))]
@ic('view-list')
def _(i):
    for k, c in enumerate((BLUE, GREEN, GOLD)): i.shape(box(6, 7+k*18, 13, 13), c); i.line(f'M25,{11+k*18}H57M25,{17+k*18}H48', INK, 2)
@ic('image-loading')
def _(i): i.shape('M12,5H50V11Q48,23 35,32Q48,41 50,53V59H12V53Q14,41 27,32Q14,23 12,11Z', GLASS); i.fill('M20,20H42Q38,26 31,31Q24,26 20,20ZM17,55Q20,46 31,42Q42,46 45,55Z', '#e0a030'); i.line('M31,30V44', '#e0a030', 1.8); i.shape(rr(8, 2, 46, 6, 2), WOOD, 1.3, False); i.shape(rr(8, 56, 46, 6, 2), WOOD, 1.3)
def eye(i, on=True):
    i.shape('M3,32Q31,0 59,32Q31,62 3,32Z', PAPER); i.shape(circ(31, 31, 13), BLUE, 1.2, False, ball=True); i.fill(circ(31, 31, 6), INK); i.fill(circ(27, 26.5, 3), '#fff')
    if not on: glyph(i, 'M10,55L52,8', '#e0281a', 4.4)
put(lambda i: eye(i), 'view-reveal', 'layer-visible-on', 'object-visible'); put(lambda i: eye(i, False), 'view-conceal', 'layer-visible-off', 'object-hidden')
put(lambda i: person(i), 'avatar-default'); put(lambda i: (person(i), plus(i, 47, 48)), 'list-add-user'); put(lambda i: (person(i), minus(i, 47, 48)), 'list-remove-user')
@ic('edit-find-user')
def _(i):
    person(i)
    with at(i, 34, 32, .9): lens(i)
def dot(c):
    def f(i): person(i); i.shape(circ(47, 48, 11), c, ball=True)
    return f
put(dot(GREEN), 'user-available'); put(dot(GOLD), 'user-away', 'user-idle'); put(dot(RED), 'user-busy'); put(dot(STEEL), 'user-offline', 'user-invisible')
# Statuskugeln
def ball(c, d=None, w=5):
    def f(i):
        i.shape(circ(31, 32, 25), c, ball=True); i.fill(ell(23, 18, 10, 6), '#fff', .5)
        if d: glyph(i, d, '#fff', w)
    return f
put(ball(GREEN, 'M20,33L28,41L43,24'), 'state-ok'); put(ball(RED, 'M22,23L40,41M40,23L22,41'), 'state-error'); put(ball(GOLD, 'M31,19V35M31,44V44.5'), 'state-warning')
put(ball(STEEL, 'M21,32H41'), 'state-offline'); put(ball(BLUE, 'M25,23V41M37,23V41'), 'state-pause')
@ic('state-sync', 'emblem-synchronizing', 'mail-send-receive')
def _(i):
    with at(i, 31, 32, 2): spin(i)
# Gesichter
def face(mouth, eyes='dots', extra=None):
    def f(i):
        i.shape(circ(31, 32, 26), ('#ffffc8', '#ffd820', '#c07804'), ball=True)
        if eyes == 'dots': i.fill(ell(22, 25, 3.2, 5), INK); i.fill(ell(40, 25, 3.2, 5), INK)
        elif eyes == 'wink': i.fill(ell(22, 25, 3.2, 5), INK); i.line('M35,26Q40,21 45,26', INK, 2.6)
        elif eyes == 'closed': i.line('M17,26Q22,21 27,26M35,26Q40,21 45,26', INK, 2.6)
        elif eyes == 'cool': i.shape('M10,20H29V27Q20,36 12,28ZM33,20H52L50,28Q42,36 33,27Z', BLACK, 1.2, False); i.line('M29,21H33', INK, 2.4)
        elif eyes == 'angry': i.line('M15,17L27,23M47,17L35,23', INK, 3); i.fill(circ(23, 27, 3.2), INK); i.fill(circ(39, 27, 3.2), INK)
        i.line(mouth, INK, 2.8)
        if extra: extra(i)
    return f
SM, SAD, FLAT = 'M17,39Q31,54 45,39', 'M18,47Q31,34 44,47', 'M20,43H42'
def grin(i): i.shape('M16,36H46Q44,54 31,54Q18,54 16,36Z', RED, 1.4, False); i.fill('M18,37.5H44L43,42H19Z', '#fff')
for n, a in {'smile': (SM,), 'plain': (FLAT,), 'sad': (SAD,), 'wink': (SM, 'wink'), 'cool': (SM, 'cool'), 'angry': (SAD, 'angry'), 'worried': ('M19,46Q25,38 31,43Q37,48 43,41',), 'uncertain': ('M20,46L42,40',),
             'smirk': ('M22,44Q36,48 44,37',), 'tired': (SAD, 'closed'), 'laugh': ('M16,36H46', 'closed', grin), 'kiss': ('M28,38Q36,40 30,43Q36,46 28,48', 'wink'),
             'surprise': ('M31,40H31.1', 'dots', lambda i: i.shape(ell(31, 44, 5.5, 7), BLACK, 1.2, False)), 'raspberry': (SM, 'dots', lambda i: i.shape('M27,45H39V52Q33,61 27,52Z', RED, 1.2, False)),
             'crying': (SAD, 'dots', lambda i: i.shape('M42,31Q51,43 43,46Q35,44 42,31Z', BLUE, 1.1, False)), 'embarrassed': (FLAT, 'dots', lambda i: (i.fill(ell(15, 37, 5, 3.4), '#f03020', .6), i.fill(ell(47, 37, 5, 3.4), '#f03020', .6))),
             'angel': (SM, 'dots', lambda i: (i.line(ell(31, 6, 15, 4), INK, 5), i.line(ell(31, 6, 15, 4), '#ffe060', 2.6))), 'devilish': (SM, 'angry', lambda i: (i.shape('M12,15L6,2L23,8Z', RED), i.shape('M50,15L56,2L39,8Z', RED))),
             'sick': ('M18,45Q22,40 26,45T34,45T43,45', 'dots', lambda i: i.shape(rr(38, 40, 22, 5, 2), GLASS, 1.1))}.items(): put(face(*a), 'face-'+n)
@ic('face-monkey')
def _(i): i.shape(circ(9, 30, 8), WOOD, ball=True); i.shape(circ(53, 30, 8), WOOD, ball=True); i.shape(circ(31, 31, 24), WOOD, ball=True); i.shape('M31,20Q44,12 47,26Q48,34 46,42Q42,54 31,54Q20,54 16,42Q14,34 15,26Q18,12 31,20Z', SKIN, 1.1, False); i.fill(circ(24, 27, 3.4), INK); i.fill(circ(38, 27, 3.4), INK); i.line('M21,42Q31,51 41,42M29,35V36M33,35V36', INK, 2.2)
# Seitenleisten
def side(right, r):
    def f(i): window(i); i.shape(box(39 if right else 7, 20, 16, 32), BLUE, 1.1, False); arrow(i, 22 if right else 40, 36, r, .5, GREEN)
    return f
put(side(False, 0), 'sidebar-expand-left', 'view-left-new'); put(side(False, 180), 'sidebar-collapse-left'); put(side(True, 180), 'sidebar-expand-right', 'view-right-new'); put(side(True, 0), 'sidebar-collapse-right')
@ic('web-browser')
def _(i): i.body.append('<g transform="translate(31,32) scale(1.1)">'); globe(i); i.body.append('</g>')
EXTRA['map-globe'] = EXTRA['web-browser']
@ic('open-link', 'open-link-symbolic-rtl')
def _(i): i.shape(box(5, 16, 40, 42), PAPER); arrow(i, 41, 22, 315, .85, BLUE)
@ic('text-wrap')
def _(i): i.line('M8,12H54M8,24H48M8,48H20', INK, 2.6); i.line('M48,24Q58,24 58,36Q58,48 46,48H38', INK, 6); i.line('M48,24Q58,24 58,36Q58,48 46,48H38', '#2fa3b0', 3.2); i.shape('M40,38V58L26,48Z', TEAL)
@ic('ac-adapter')
def _(i): i.line('M31,42V50Q31,59 44,58H60', INK, 6); i.line('M31,42V50Q31,59 44,58H60', '#5c6168', 3); i.shape(box(20, 4, 6, 15), GOLD, 1.2); i.shape(box(36, 4, 6, 15), GOLD, 1.2); i.shape('M12,18H50V28Q50,44 31,44Q12,44 12,28Z', DARK); i.line('M14.5,20.5H47', '#fff', 1.4, .6)
@ic('emblem-system')
def _(i):
    with at(i, 31, 32, 1.8): gear(i)
@ic('gtk-convert')
def _(i): arrow(i, 31, 20, 0, .85, GREEN); arrow(i, 31, 45, 180, .85, BLUE)
def plug(i, on):
    g = 0 if on else 7
    i.line(f'M2,32H{14-g/2}', INK, 6); i.line(f'M2,32H{14-g/2}', '#7b818a', 3); i.line(f'M{48+g/2},32H61', INK, 6); i.line(f'M{48+g/2},32H61', '#7b818a', 3)
    i.shape(box(30-g, 24, 8, 4), GOLD, 1); i.shape(box(30-g, 36, 8, 4), GOLD, 1); i.shape(f'M{30-g},18V46H{22-g}Q{12-g},46 {12-g},32Q{12-g},18 {22-g},18Z', BLUE); i.shape(f'M{32+g},18V46H{40+g}Q{50+g},46 {50+g},32Q{50+g},18 {40+g},18Z', GREEN if on else RED)
put(lambda i: plug(i, True), 'gtk-connect'); put(lambda i: plug(i, False), 'gtk-disconnect')
def net(a, b, bad=None):
    def f(i):
        for x, y, c in ((2, 2, a), (24, 23, b)):
            with at(i, x, y, .62): monitor(i, c)
        if bad: bad(i)
    return f
ON, OFF = ('#c4ecff', '#30b0f0', '#1060b0'), ('#3c4a60', '#1c2838', '#0c1018')
put(net(OFF, OFF), 'network-idle'); put(net(ON, OFF), 'network-transmit'); put(net(OFF, ON), 'network-receive'); put(net(ON, ON), 'network-transmit-receive'); put(net(OFF, OFF, lambda i: cross(i, 47, 18, .6)), 'network-error', 'network-offline')
@ic('appointment-soon', 'alarm')
def _(i): i.shape(circ(14, 12, 8), GOLD, ball=True); i.shape(circ(48, 12, 8), GOLD, ball=True); i.shape('M14,50L20,54L13,61L8,58ZM48,50L42,54L49,61L54,58Z', DARK, 1.2); i.shape(circ(31, 34, 23), GOLD); i.shape(circ(31, 34, 17.5), PAPER, 1.2, False, ball=True); i.line('M31,34V21M31,34L41,38', INK, 2.8); i.line('M31,18V19M47,34H46M31,50V49M15,34H16', INK, 1.8)
@ic('software-update-available')
def _(i):
    crate(i)
    with at(i, 44, 42, 1.1): spin(i)
@ic('software-update-urgent')
def _(i): crate(i); i.shape('M45,26L62,58H28Z', RED); glyph(i, 'M45,38V47M45,52.6V53', '#fff', 2.4)
@ic('system-software-install', 'edit-download')
def _(i):
    crate(i)
    with at(i, 30, 17, .95): arrow_down(i)
@ic('cloud-upload')
def _(i): i.shape('M8,44A12,12 0 0 1 11,22A17,17 0 0 1 43,18A14,14 0 0 1 50,44Z', ('#ffffff', '#f0f4f8', '#a8b4c4')); arrow(i, 31, 42, 270, .85, GREEN)
@ic('cloud-download')
def _(i): i.shape('M8,44A12,12 0 0 1 11,22A17,17 0 0 1 43,18A14,14 0 0 1 50,44Z', ('#ffffff', '#f0f4f8', '#a8b4c4')); arrow(i, 31, 42, 90, .85, BLUE)
@ic('display-brightness')
def _(i): D['jhelioviewer'](i)
@ic('list-remove-all')
def _(i): lines(i, 12, 7, 6, 40); cross(i, 44, 44, .8)
@ic('window-list')
def _(i):
    with at(i, 0, 0, .7): window(i)
    with at(i, 9, 9, .7): window(i, GREEN)
    with at(i, 18, 18, .7): window(i, GOLD)
def star(i, r=28, n=5, q=.42, c=GOLD): i.shape(poly(*[(31+(r if k % 2 == 0 else r*q)*math.sin(k*math.pi/n), 33-(r if k % 2 == 0 else r*q)*math.cos(k*math.pi/n)) for k in range(2*n)]), c)
put(lambda i: star(i), 'draw-star', 'draw-polygon-star')
@ic('draw-spiral')
def _(i): glyph(i, 'M' + 'L'.join(f'{31+t*1.5*math.cos(t*1.05):.1f},{32+t*1.5*math.sin(t*1.05):.1f}' for t in [k*.35 for k in range(2, 50)]), '#3d9ad8', 3)
def drop(c):
    def f(i):
        with at(i, 13, 50, 1, 45): i.shape('M-3.5,-28H3.5V-4L0,8L-3.5,-4Z', GLASS, 1.2); i.shape('M-3.5,-14H3.5V-4L0,8L-3.5,-4Z', c, 1, False); i.shape(rr(-8, -34, 16, 6, 2), STEEL, 1.2); i.shape(rr(-6, -54, 12, 21, 6), DARK, 1.3)
        i.shape(box(40, 44, 16, 16), c)
    return f
put(drop(('#fff', '#fff')), 'color-picker-white'); put(drop(STEEL), 'color-picker-grey'); put(drop(BLACK), 'color-picker-black'); put(drop(RED), 'gtk-color-picker', 'color-select')
def grad(kind):
    def f(i): i.shape(box(6, 8, 50, 48), ('#ffffff', '#3d9ad8', '#0c2c5c'), dir=(0, 0, 1, 0), ball=kind == 'r')
    return f
put(grad('l'), 'color-gradient', 'paint-gradient-linear'); put(grad('r'), 'paint-gradient-radial', 'mask-alpha'); put(lambda i: i.shape(box(6, 8, 50, 48), (BLUE[1], BLUE[1])), 'paint-solid')
@ic('paint-none')
def _(i): i.shape(box(6, 8, 50, 48), PAPER); glyph(i, 'M12,50L50,14', '#e0281a', 4)
@ic('camera-switch')
def _(i):
    with at(i, 29, 26, 1.25): cam(i)
    with at(i, 45, 46, 1): spin(i)
@ic('audio-off')
def _(i): i.shape('M5,23H16L31,9V55L16,41H5Z', BLUE); cross(i, 46, 32, .6)
EXTRA['player-volume-muted'] = EXTRA['audio-off']
@ic('kdenlive-show-video')
def _(i):
    with at(i, 6, 12, 1.15): film(i)
@ic('kdenlive-hide-video')
def _(i): EXTRA['kdenlive-show-video'](i); cross(i, 46, 46, .65)
@ic('media-tape')
def _(i): i.shape(rr(4, 12, 54, 40, 3), DARK); i.shape(box(9, 16, 44, 18), PAPER, 1, False); i.line('M7,14.5H54', '#fff', 1.3, .5); [i.shape(circ(x, 27, 6), STEEL, 1.1, False) for x in (20, 42)]; i.shape('M16,52L19,41H43L46,52Z', STEEL, 1.1, False)
# Emoji-Rubriken
put(lambda i: (i.shape('M31,60V32', WOOD, 5), i.shape('M31,36Q6,38 6,10Q30,10 31,36Z', GREEN), i.shape('M31,46Q32,22 57,20Q58,46 31,46Z', GREEN)), 'emoji-nature')
put(lambda i: (i.shape('M31,18Q20,10 11,18Q3,28 10,44Q18,62 31,56Q44,62 52,44Q59,28 51,18Q42,10 31,18Z', RED, ball=True), i.line('M31,18Q30,9 35,4', INK, 3), i.shape('M34,12Q40,2 52,5Q48,15 34,12Z', GREEN, 1.2), i.fill(ell(18, 27, 4, 7), '#fff', .5)), 'emoji-food')
put(EXTRA['avatar-default'], 'emoji-people', 'emoji-body', 'actor', 'preferences-desktop-personal'); put(EXTRA['flag-red'], 'emoji-flags')
put(lambda i: (i.shape(circ(31, 32, 26), PAPER, ball=True), i.line('M31,32V15M31,32L43,39', INK, 3), i.line('M31,9V11M54,32H52M31,55V53M8,32H10', INK, 2)), 'emoji-recent')
put(lambda i: i.shape('M31,57Q2,36 6,18Q12,4 25,9Q30,12 31,17Q32,12 37,9Q50,4 56,18Q60,36 31,57Z', RED, ball=True), 'emoji-symbols')
put(lambda i: (i.shape('M22,42H40V56Q31,62 22,56Z', STEEL), i.shape('M31,3Q51,4 51,23Q50,32 42,43H20Q12,32 11,23Q11,4 31,3Z', ('#ffffe0', '#ffe060', '#d09010'), ball=True), i.line('M23,48H39M23,53H39', INK, 1.3)), 'emoji-objects')
put(lambda i: (i.shape('M8,34L14,18Q16,14 21,14H41Q46,14 48,18L54,34Z', GLASS), i.shape(rr(3, 32, 56, 18, 5), RED), i.shape(circ(15, 51, 7.5), DARK, ball=True), i.shape(circ(47, 51, 7.5), DARK, ball=True), i.shape(circ(9, 40, 3), GOLD, 1, False), i.shape(circ(53, 40, 3), GOLD, 1, False), i.line('M31,15V32', INK, 1.6)), 'emoji-travel')
put(lambda i: (i.shape(circ(31, 32, 26), PAPER, ball=True), i.shape(poly(*[(31+10*math.sin(k*2*math.pi/5), 32-10*math.cos(k*2*math.pi/5)) for k in range(5)]), BLACK, 1.1, False), i.line(''.join(f'M{31+10*math.sin(a):.1f},{32-10*math.cos(a):.1f}L{31+25*math.sin(a):.1f},{32-25*math.cos(a):.1f}' for a in [k*2*math.pi/5 for k in range(5)]), INK, 2)), 'emoji-activities')
# Etiketten, Aufgaben, Dokumente mit Zusatzzeichen
def mix(b, *e):
    def f(i): b(i); [x(i) for x in e]
    return f
S_ = lambda i: (sheet(i), lines(i)); TAG = lambda i: (i.shape('M4,8H30L58,36L36,58L4,30Z', GOLD), i.shape(circ(15, 18, 4), PAPER, 1.2, False), i.line('M7,10.5H29', '#fff', 1.5, .8))
X_ = lambda i: cross(i, 46, 46, .65); OK_ = lambda i: check(i, 44, 45, .62); GEAR_ = lambda i: (i.body.append('<g transform="translate(45,46) scale(.95)">'), gear(i), i.body.append('</g>'))
SP_ = lambda i: (i.body.append('<g transform="translate(45,45)">'), spin(i), i.body.append('</g>')); PEN_ = lambda i: (i.body.append('<g transform="translate(34,58) rotate(32)">'), pencil(i), i.body.append('</g>')); WARN_ = lambda i: (i.shape('M45,30L61,59H29Z', GOLD), i.line('M45,41V49M45,54V54.5', INK, 3))
put(mix(TAG, X_), 'tag-delete'); put(mix(TAG, SP_), 'tag-reset'); put(mix(TAG, GEAR_), 'tag-properties'); put(mix(TAG, OK_), 'tag-assigned'); put(mix(TAG, lambda i: (i.shape(circ(46, 46, 13), PAPER, ball=True), i.line('M46,46V38M46,46L51,49', INK, 2))), 'tag-recents')
put(mix(S_, OK_), 'document-edit-verify'); put(mix(S_, GEAR_), 'document-page-setup', 'run-build-file', 'dialog-xml-editor'); put(mix(S_, X_), 'script-error', 'state-download-error'); put(mix(S_, WARN_), 'emblem-unreadable'); put(mix(S_, lambda i: plus(i)), 'entry-new', 'insert-object'); put(mix(S_, PEN_), 'edit', 'text-field', 'edit-paste-style')
put(mix(lambda i: EXTRA['checkbox-checked'](i), WARN_), 'task-past-due'); put(lambda i: EXTRA['checkbox-checked'](i), 'task-due', 'view-task')
put(lambda i: (i.shape(box(6, 8, 18, 18), BLUE), i.shape(box(36, 36, 20, 20), GREEN), i.line('M15,26V46H36', INK, 5), i.line('M15,26V46H36', '#e8b020', 2.4)), 'draw-connector', 'preferences-devices-tree')
@ic('tool-pointer')
def _(i): i.shape('M14,4V50L25,40L33,59L42,55L34,37H50Z', PAPER)
@ic('edit-select-lasso')
def _(i): glyph(i, 'M22,46Q2,40 6,24Q12,6 34,8Q58,10 56,26Q53,44 30,43Q18,42 19,50Q21,57 14,60', '#e8b020', 3)
# Vergrößern
def zoom(e):
    def f(i):
        with at(i, 6, 6, 1.75): lens(i)
        e(i)
    return f
put(zoom(lambda i: i.shape('M18,12H27L33,18V34H18Z', PAPER, 1.2, False)), 'zoom-fit-page', 'zoom-fit-drawing'); put(zoom(lambda i: i.line('M16,15H33V33H16Z', '#c01810', 2.2)), 'zoom-fit-selection', 'zoom-select-fit'); put(zoom(lambda i: glyph(i, 'M17,24H31M24,17V31', '#3fae3a', 3)), 'zone-in', 'file-zoom-in'); put(zoom(lambda i: glyph(i, 'M17,24H31', '#e0281a', 3)), 'zone-out')
put(zoom(lambda i: tri(i, 180, .5, 23, 24)), 'zoom-previous'); put(zoom(lambda i: tri(i, 0, .5, 24, 24)), 'zoom-next'); put(zoom(lambda i: i.shape(box(16, 16, 7, 7), RED, .9, False) or i.shape(box(24, 24, 7, 7), BLUE, .9, False)), 'zoom-pixels', 'zoom-draw')
@ic('keyframe-record')
def _(i): i.shape(circ(31, 32, 24), STEEL, ball=True); i.shape(circ(31, 32, 14), RED, 1.2, False, ball=True)
dia = lambda i: i.shape('M31,8L55,32L31,56L7,32Z', GOLD)
put(mix(dia, lambda i: plus(i)), 'keyframe-add'); put(mix(dia, lambda i: arrow(i, 46, 46, 180, .55)), 'keyframe-previous'); put(mix(dia, lambda i: arrow(i, 46, 46, 0, .55)), 'keyframe-next')

EXTRA_ALIAS = {k: t for t, ks in {
 'dialog-cancel': 'gtk-cancel gtk-no', 'dialog-ok': 'gtk-ok gtk-apply gtk-yes', 'document-edit': 'gtk-edit', 'preferences-desktop-font': 'gtk-select-font', 'help-contents': 'gtk-index help-faq',
 'bookmarks': 'user-bookmarks', 'drive-removable-media': 'media-removable', 'folder-open': 'folder-visiting folder-drag-accept', 'text-html': 'folder-html', 'folder-development': 'folder-projects',
 'folder-documents': 'emblem-documents', 'folder-download': 'emblem-downloads', 'folder-pictures': 'emblem-photos', 'user-desktop': 'emblem-desktop', 'internet-mail': 'emblem-mail mail-client', 'preferences-desktop-default-applications': 'preferences-desktop-filetype-association',
 'edit-clear-locationbar-rtl': 'edit-clear-rtl', 'preferences-system-network-sharing': 'preferences-system-sharing', 'preferences-desktop-search': 'preferences-system-search', 'go-last': 'go-last-view-page', 'go-first': 'go-first-view-page',
 'go-next': 'go-previous-rtl go-jump-definition window-next', 'go-previous': 'window-previous', 'edit-undo': 'gtk-undelete-ltr', 'edit-redo': 'edit-undo-rtl document-revert-rtl', 'format-indent-more': 'format-indent-less-rtl', 'document-send': 'document-send-rtl',
 'preferences-desktop-locale': 'language-chooser', 'list-remove': 'spinbox-decrease', 'object-rotate-right': 'image-rotate-right osd-rotate-cw', 'object-rotate-left': 'osd-rotate-ccw', 'input-keyboard-virtual': 'input-keyboard-virtual-hide input-keyboard-virtual-show input-keyboard-color',
 'preferences-desktop-user': 'addressbook-details', 'plasma': 'kde-frameworks', 'preferences-desktop-keyboard-shortcut': 'help-keybord-shortcuts', 'mail-sent': 'mail-folder-sent', 'mail-receive': 'mail-folder-inbox', 'transform-move': 'handle-move preferences-system-windows-move',
 'system-hibernate': 'xfsm-hibernate', 'applications-utilities': 'applications-accessories', 'system-software-update': 'software-updates-updates software-updates-additional software-updates-release kpackagekit-updates', 'view-refresh': 'edit-clone-refresh',
 'window-close': 'mobile-close-app', 'virtual-desktops': 'mobile-task-switcher', 'help-about': 'dialog-information-about', 'office-calendar': 'text-vcalendar resource-calendar-insert', 'kopete': 'im-icq im-aim im-jabber im-irc im-yahoo im-matrix im-mastodon', 'preferences-desktop-effects': 'preferences-desktop-animations show-gpu-effects',
 'configure': 'offline-settings', 'user-trash': 'albumfolder-user-trash', 'edit-copy': 'edit-clone document-equal', 'object-group': 'edit-group', 'preferences-desktop-user-password': 'preferences-online-accounts', 'internet-web-browser': 'plasma-browser-integration', 'preferences-desktop-theme-global': 'application-x-theme',
 'edit-find': 'quickopen-file', 'view-list-tree': 'view-catalog', 'image-x-generic': 'image-x-adobe-dng image-jpeg2000 dialog-icon-preview', 'text-plain': 'text-x-preview text-x-texinfo', 'audio-x-generic': 'audio-ac3', 'draw-brush': 'draw-calligraphic tool-spray', 'measure': 'tool-measure', 'edit-delete': 'edit-delete-remove',
 'layer-new': 'dialog-layers', 'format-fill-color': 'object-fill dialog-fill-and-stroke', 'format-stroke-color': 'object-stroke', 'transform-scale': 'dialog-transform', 'overflow-menu': 'overflow-menu-right', 'show-grid': 'grid-rectangular',
}.items() for k in ks.split()}
