"""Zustandssymbole aus GNOME/GTK: Grundmotiv plus kleines Zustandszeichen. Ergänzt werkzeug_symbole."""
from werkzeug_symbole import *
def small(fn, x, y, k):
    def f(i):
        with at(i, x, y, k): fn(i)
    return f
def spinner(i):
    with at(i, 46, 47, .95): spin(i)
def off(i): cross(i, 47, 47, .55)
def q(i): i.shape(circ(47, 47, 12), GOLD, ball=True); i.line('M47,40V48M47,53V53.4', INK, 3)
def lk(i): lock(i, False, 32, 30, .5)
GRAU = STEEL
# Funk und Netz
def bt(c=BLUE):
    def f(i): i.shape(ell(31, 32, 20, 28), c, ball=True); glyph(i, 'M21,22L41,42L31,52V12L41,22L21,42', '#fff', 3)
    return f
def wifi(c='#3d9ad8'):
    def f(i): glyph(i, 'M7,24Q31,2 55,24M16,35Q31,21 46,35', c, 5); i.shape(circ(31, 49, 6.5), BLUE if c != '#a4aab2' else GRAU, ball=True)
    return f
def cell(n, c=GREEN):
    def f(i): [i.shape(box(5+k*13.5, 46-k*11, 10, 12+k*11), c if k < n else GRAU) for k in range(4)]
    return f
def lan(c=BLUE):
    def f(i): i.shape(box(27, 28, 8, 16), GRAU, 1.1); i.shape(box(6, 40, 50, 7), GRAU, 1.2); [i.shape(box(x, 46, 13, 12), c) for x in (6, 24.5, 43)]; i.shape(box(20, 6, 22, 23), c)
    return f
def vpn(c=GOLD):
    def f(i): EXTRA['web-browser'](i); i.shape(rr(27, 38, 32, 21, 2), c); i.line('M34,38V33A9,9 0 0 1 52,33V38', INK, 6); i.line('M34,38V33A9,9 0 0 1 52,33V38', '#c3c7cd', 3); i.fill(circ(43, 48, 3), INK)
    return f
put(bt(), 'bluetooth', 'bluetooth-active'); put(bt(GRAU), 'bluetooth-disconnected'); put(mix(bt(GRAU), off), 'bluetooth-disabled', 'bluetooth-hardware-disabled'); put(mix(bt(), spinner), 'bluetooth-acquiring')
put(wifi(), 'network-wireless-connected'); put(mix(wifi('#a4aab2'), off), 'network-wireless-disabled', 'network-wireless-hardware-disabled', 'network-wireless-offline'); put(mix(wifi(), q), 'network-wireless-no-route')
put(mix(lan(), spinner), 'network-wired-acquiring'); put(mix(lan(), q), 'network-wired-no-route', 'network-no-route')
put(mix(vpn(), spinner), 'network-vpn-acquiring'); put(mix(vpn(GRAU), off), 'network-vpn-disabled', 'network-vpn-disconnected'); put(mix(vpn(), q), 'network-vpn-no-route')
for n, k in dict(none=0, weak=1, ok=2, good=3, excellent=4).items(): put(cell(k), 'network-cellular-signal-'+n)
put(cell(4), 'network-cellular', 'network-cellular-connected', *['network-cellular-'+x for x in '2g 3g 4g 5g edge gprs hspa'.split()]); put(mix(cell(0), off), 'network-cellular-disabled', 'network-cellular-hardware-disabled', 'network-cellular-offline'); put(mix(cell(4), spinner), 'network-cellular-acquiring'); put(mix(cell(4), q), 'network-cellular-no-route')
# Akku
def bat(p, bolt=False):
    def f(i):
        i.shape(box(24, 3, 14, 7), GRAU, 1.2); i.shape(rr(14, 8, 34, 52, 4), DARK); h = 44*p/100
        if h: i.shape(box(18.5, 56-h, 25, h), GREEN if p > 30 else GOLD if p > 10 else RED, 1, False, (0, 0, 1, 0))
        if bolt: i.shape('M36,14L20,37H30L26,55L43,30H33Z', GOLD)
    return f
for p in range(0, 101, 10): put(bat(p), f'battery-level-{p}'); put(bat(p, True), f'battery-level-{p}-charging', f'battery-level-{p}-plugged-in', f'battery-level-{p}-charged')
put(bat(100, True), 'battery-action', 'gnome-power-manager', 'uninterruptible-power-supply')
gauge = lambda a, c: lambda i: (i.shape('M4,46A27,27 0 0 1 58,46V52H4Z', c), i.shape('M11,46A20,20 0 0 1 51,46Z', PAPER, 1.1, False), glyph(i, a, '#e0281a', 2.4), i.shape(circ(31, 45, 4), DARK, 1, False))
put(gauge('M31,45L31,28', BLUE), 'power-profile-balanced'); put(gauge('M31,45L45,34', RED), 'power-profile-performance'); put(gauge('M31,45L17,34', GREEN), 'power-profile-power-saver')
# Geräte an/aus
MIC = small(mic, 31, 31, 1); CAM = small(cam, 31, 30, 1.35); PAD = lambda i: (i.shape(rr(6, 10, 50, 42, 4), GRAU), i.line('M7,40H55M31,40V52', INK, 1.4), i.line('M9,12.8H53', '#fff', 1.3))
put(mix(MIC, off), 'microphone-disabled', 'microphone-hardware-disabled'); put(mix(CAM, off), 'camera-disabled', 'camera-hardware-disabled'); put(mix(PAD, off), 'touchpad-disabled', 'touch-disabled')
AIR = lambda i: i.shape('M31,3Q36,6 36,16V24L58,38V44L36,37V50L43,55V59L31,56L19,59V55L26,50V37L4,44V38L26,24V16Q26,6 31,3Z', BLUE)
put(AIR, 'airplane-mode'); put(mix(AIR, off), 'airplane-mode-disabled')
PIN = lambda i: (i.shape('M31,60Q12,36 12,22A19,19 0 0 1 50,22Q50,36 31,60Z', RED), i.shape(circ(31, 22, 7.5), PAPER, 1.1, False, ball=True))
put(PIN, 'location-services-active'); put(mix(PIN, off), 'location-services-disabled')
BOLT = lambda i: i.shape('M38,2L12,34H28L20,60L50,24H33Z', GOLD)
put(BOLT, 'thunderbolt'); put(mix(BOLT, spinner), 'thunderbolt-acquiring')
MOON = lambda i: i.shape('M40,5A27,27 0 1 0 57,42A23,23 0 0 1 40,5Z', GOLD)
put(MOON, 'night-light'); put(mix(MOON, off), 'night-light-disabled')
PHONE = lambda i: (i.shape(rr(17, 3, 28, 56, 4), DARK), i.shape(box(20.5, 10, 21, 38), BLUE, 1, False), i.shape(circ(31, 53.5, 2.6), GRAU, .8, False))
put(PHONE, 'multimedia-player-apple-ipod-touch', 'orientation-portrait-left', 'orientation-portrait-right'); put(lambda i: (i.body.append('<g transform="translate(62,0) rotate(90)">'), PHONE(i), i.body.append('</g>')), 'orientation-landscape', 'orientation-landscape-inverse', 'computer-apple-ipad')
put(mix(PHONE, spinner), 'rotation-allowed'); put(mix(PHONE, lk), 'rotation-locked')
HOER = lambda i: i.shape('M4,30Q5,10 31,10Q57,10 58,30V36L43,38V28Q31,24 19,28V38L4,36Z', RED)
put(HOER, 'phone-old', 'modem'); put(mix(HOER, lambda i: arrow(i, 31, 47, 135, .5, GREEN)), 'call-incoming'); put(mix(HOER, lambda i: arrow(i, 31, 47, 315, .5, BLUE)), 'call-outgoing'); put(mix(HOER, lambda i: cross(i, 31, 48, .5)), 'call-missed')
put(lambda i: [i.shape(box(8+a*16, 5+b*14, 13, 11), PAPER) for a in range(3) for b in range(4)], 'input-dialpad')
mon = lambda x, y, k, c=BLUE: small(lambda i: monitor(i, c), x, y, k)
put(mon(0, 0, 1), 'video-single-display'); put(mix(mon(0, 14, .5), mon(30, 14, .5)), 'video-joined-displays'); put(mix(mon(0, 0, .72), mon(20, 20, .68)), 'view-mirror'); put(mix(mon(0, 0, 1), lambda i: arrow(i, 31, 26, 270, .55, GREEN)), 'screen-shared', 'preferences-desktop-remote-desktop')
put(lambda i: (i.shape(rr(4, 20, 54, 28, 4), GRAU), i.shape(circ(20, 34, 10), BLUE, 1.2, False, ball=True), i.line('M38,28H52M38,34H52M38,40H52', INK, 1.6)), 'display-projector')
put(lambda i: (i.shape(rr(3, 20, 56, 26, 3), GRAU), [i.shape(box(7+a*8.2, 24+b*7, 6, 5), PAPER, .8, False) for a in range(6) for b in range(3)], i.line('M31,14V4M17,15L12,6M45,15L50,6', '#e8b020', 3)), 'keyboard-brightness')
# Anmeldung, Datenschutz
def finger(i): i.shape(ell(31, 32, 22, 28), SKIN, ball=True); i.line('M17,40Q15,16 31,15Q47,16 45,40M23,46Q20,23 31,22Q42,23 39,46M31,50V31', INK, 2)
put(finger, 'auth-fingerprint'); put(mix(lambda i: person(i), OK_), 'auth-face'); put(lambda i: (i.shape(rr(3, 13, 56, 38, 4), BLUE), i.shape(rr(10, 24, 14, 12, 2), GOLD, 1.1, False), i.line('M10,30H24M17,24V36', INK, 1), i.line('M30,42H52', '#fff', 2.4)), 'auth-smartcard')
put(mix(lambda i: eye(i), lk), 'preferences-system-privacy', 'user-not-tracked'); put(mix(lambda i: person(i), lk), 'preferences-system-parental-controls'); put(dot(PURPLE), 'user-status-pending')
# Auswahl, Listen, Ansichten
def radio(d):
    def f(i): i.shape(circ(31, 32, 22), PAPER, ball=True); d(i)
    return f
put(radio(lambda i: i.shape(circ(31, 32, 11), GREEN, 1.1, False, ball=True)), 'radio-checked'); put(radio(lambda i: i.shape(box(20, 28, 22, 8), TEAL, 1.1, False)), 'radio-mixed')
put(EXTRA['checkbox-checked'], 'selection-mode'); put(EXTRA['view-list'], 'view-list-bullet')
put(lambda i: [(glyph(i, d, c, 2.4), i.line(f'M26,{y}H57M26,{y+6}H48', INK, 2)) for d, c, y in (('M10,9L14,6V18', '#3d9ad8', 10), ('M9,26Q12,22 16,25Q17,29 9,36H17', '#3fae3a', 28), ('M9,42H16L12,47Q18,48 15,53Q12,55 9,53', '#e8b020', 46))], 'view-list-ordered')
put(EXTRA['view-grid'], 'view-app-grid', 'preferences-desktop-apps'); put(EXTRA['text-wrap'], 'view-wrapped'); put(lambda i: [i.line(f'M10,{y}H52', INK, 4) or i.line(f'M10,{y}H52', '#c3c7cd', 1.6) for y in (22, 32, 42)], 'list-drag-handle')
sm = lambda x, y, k: small(lambda i: (sheet(i), lines(i)), x, y, k)
put(sm(0, 0, 1), 'view-paged', 'format-text-plaintext', 'error-correct'); put(mix(sm(0, 14, .5), sm(29, 14, .5)), 'view-dual'); put(mix(sm(14, 0, .5), sm(14, 31, .5)), 'view-continuous')
put(lambda i: (i.shape('M22,4H40L37,20L48,32H14L25,20Z', RED), i.shape('M29,32H33L31,60Z', GRAU, 1.1)), 'view-pin'); put(side(True, 180), 'sidebar-show-right')
put(lambda i: (i.shape('M12,5H50V60L31,46L12,60Z', BLUE),), 'selection-start', 'selection-end')
put(lambda i: (sheet(i), glyph(i, 'M20,48L30,22L40,48M24,39H36', '#d02010', 3)), 'format-text-rich', 'format-text-direction')
def half(i): star(i, c=GRAU); i.body.append('<clipPath id="h"><rect width="31" height="64"/></clipPath><g clip-path="url(#h)">'); star(i); i.body.append('</g>')
put(half, 'semi-starred'); put(mix(lambda i: star(i), lambda i: plus(i)), 'star-new'); put(EXTRA['emoji-symbols'], 'emote-love'); put(mix(lambda i: bubble(i, BLUE), lambda i: plus(i)), 'chat-message-new')
wins = lambda n: lambda i: [small(lambda j: window(j, (BLUE, GREEN, GOLD)[k]), k*9, k*9, .7)(i) for k in range(n)]
put(wins(3), 'preferences-desktop-multitasking', 'focus-windows'); put(lambda i: window(i), 'focus-top-bar', 'focus-legacy-systray')
# Gesichter, Wetter
put(face('M20,45Q31,36 42,46', 'dots', lambda i: i.line('M16,16L26,14', INK, 2.4)), 'face-confused'); put(face('M22,43H40M25,39V47M31,39V47M37,39V47'), 'face-shutmouth'); put(face('M31,43H31.1', 'closed', lambda i: i.shape(ell(31, 45, 8, 9), BLACK, 1.2, False)), 'face-yawn'); put(face(SM, 'dots', lambda i: i.line(circ(21, 25, 8)+circ(41, 25, 8)+'M29,25H33', INK, 2.2)), 'face-glasses')
SUN = lambda i: D['jhelioviewer'](i)
def horizon(r):
    def f(i): SUN(i); i.shape(box(2, 36, 58, 24), TEAL); arrow(i, 31, 48, r, .42, GOLD)
    return f
put(horizon(270), 'daytime-sunrise'); put(horizon(90), 'daytime-sunset')
put(lambda i: [i.shape(ell(31+dx, 8+k*9.5, 26-k*4.4, 5.4), GRAU) for k, dx in enumerate((0, 3, -1, 3, 0, 2))], 'weather-tornado'); put(lambda i: glyph(i, 'M4,22H38Q48,21 46,12Q43,5 36,10M4,33H52Q62,35 57,44Q51,49 47,43M4,44H30Q39,46 35,54Q30,59 26,54', '#7fb8dc', 3.6), 'weather-windy')
put(lambda i: [i.shape(circ(12+k*19, 32, 6.5), BLUE, ball=True) for k in range(3)], 'content-loading')
# ArtCraft-Reihe: gleiches Sternzeichen wie der Starter
def craft(b): return mix(b, small(lambda i: star(i, 26), 30, 29, .55))
CRAFT = {'photocraft': small(photo, 4, 9, 1.3), 'wordcraft': S_, 'pdfcraft': mix(small(lambda i: sheet(i), 0, 0, 1), lambda i: i.shape(box(4, 20, 34, 15), RED, 1.2) or glyph(i, 'M9,32V24H13V28H9M18,32V24Q24,25 23,29Q22,32 18,32M28,32V24H33M28,28H32', '#fff', 1.4)), 'soundcraft': D['audacious'], 'deckcraft': D['org.xfce.panel']}
def deck(i): i.shape(box(4, 8, 54, 38), PAPER); i.shape(box(2, 4, 58, 6), WOOD, 1.2); i.line('M31,46V60M31,48L18,60M31,48L44,60', INK, 3); [i.shape(box(12+k*11, 40-h, 8, h), c, 1, False) for k, (h, c) in enumerate(((12, BLUE), (19, GREEN), (25, RED)))]
CRAFT['deckcraft'] = deck
for n, b in CRAFT.items(): put(craft(b), 'ai.storyteller.'+n)
EXTRA_ALIAS.update({k: t for t, ks in {'extension': 'application-x-addon', 'media-optical': 'application-x-appliance', 'cpu': 'application-x-firmware', 'audio-volume-high': 'audio-volume-overamplified', 'preferences-desktop-color': 'colorimeter-colorhug preferences-color',
 'preferences-desktop-theme-global': 'preferences-desktop-appearance', 'preferences-desktop-user-password': 'goa-panel', 'drive-removable-media': 'media-zip', 'hwinfo': 'preferences-system-details preferences-system-devices', 'preferences-desktop-notification-bell': 'preferences-system-notifications', 'accessories-text-editor': 'text-editor'}.items() for k in ks.split()})
