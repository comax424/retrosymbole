#!/usr/bin/env python3
"""Stilprobe im KDE-Classic-Schema. Jedes Symbol nutzt nur die Helfer unten: sie SIND das Schema."""
import os
INK = '#141414'
PAPER = ('#ffffff', '#fcf8f0', '#d9c8a8'); STEEL = ('#ffffff', '#c3c7cd', '#7b818a')
DARK = ('#5c6168', '#2c3036', '#060708'); BLUE = ('#c4ecff', '#3d9ad8', '#1a5c9e')
TEAL = ('#c8f4f4', '#2fa3b0', '#0e5560'); GOLD = ('#fffbc0', '#e8b020', '#8a5a04')
RED = ('#ffb0a0', '#e0281a', '#6a0804'); GREEN = ('#d0ffc0', '#3fae3a', '#0f5a18')
ORANGE = ('#ffe0a0', '#f08a1c', '#9a3c04'); PURPLE = ('#e8d0ff', '#8a4fd0', '#3c1674')

class Icon:
    def __init__(s): s.defs = []; s.body = []
    def grad(s, c, d=(0, 0, 1, 1)):
        i = f'g{len(s.defs)}'; st = ''.join(f'<stop offset="{k/(len(c)-1):g}" stop-color="{x}"/>' for k, x in enumerate(c))
        s.defs.append(f'<linearGradient id="{i}" x1="{d[0]}" y1="{d[1]}" x2="{d[2]}" y2="{d[3]}">{st}</linearGradient>'); return f'url(#{i})'
    def ball(s, c):
        i = f'g{len(s.defs)}'; st = ''.join(f'<stop offset="{k/(len(c)-1):g}" stop-color="{x}"/>' for k, x in enumerate(c))
        s.defs.append(f'<radialGradient id="{i}" cx=".35" cy=".3" r=".8">{st}</radialGradient>'); return f'url(#{i})'
    def shadow(s, d):  # drei Stufen nach rechts unten
        s.body += [f'<path d="{d}" fill="#000" fill-opacity=".16" transform="translate({k:g},{k*.83:.2f})"/>' for k in (1, 2, 3)]
    def shape(s, d, c, w=1.4, shadow=True, dir=(0, 0, 1, 1), ball=False):
        if shadow: s.shadow(d)
        s.body.append(f'<path d="{d}" fill="{s.ball(c) if ball else s.grad(c, dir)}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>')
    def line(s, d, col=INK, w=1, op=1): s.body.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    def fill(s, d, col, op=1): s.body.append(f'<path d="{d}" fill="{col}" fill-opacity="{op}"/>')
    def svg(s): return ('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64"><defs>'
                        + ''.join(s.defs) + '</defs>' + ''.join(s.body) + '</svg>\n')
def circ(x, y, r): return f'M{x-r},{y}A{r},{r} 0 1 1 {x+r},{y}A{r},{r} 0 1 1 {x-r},{y}Z'
def box(x, y, w, h): return f'M{x},{y}H{x+w}V{y+h}H{x}Z'

def obsidian(i):
    i.shape('M30,3L50,16L54,40L38,60L16,54L8,32L16,12Z', PURPLE)
    i.fill('M30,3L16,12L8,32L26,26Z', '#fff', .45); i.fill('M30,3L50,16L26,26Z', '#fff', .18)
    i.fill('M26,26L50,16L54,40L38,60Z', '#1c0640', .3); i.fill('M8,32L26,26L38,60L16,54Z', '#1c0640', .12)
    i.line('M30,3L26,26L8,32M26,26L50,16M26,26L38,60', INK, .9); i.line('M28,6L17,13.4L10.5,30', '#fff', 1.3, .8)
def nextcloud(i):
    i.shape('M10,8L28,13L32,9L46,13L50,18V54L10,44Z', STEEL)
    i.shape('M5,13L27,19L31,24L46,28V60L5,49Z', BLUE, dir=(0, 0, .3, 1))
    i.line('M7,16L26,21.2L30,26L45,30', '#fff', 1.4, .7)
    i.shape('M27,56A8,8 0 0 1 28,40A11,11 0 0 1 48,36A10,10 0 0 1 56,56Z', ('#fff', '#f4f7fa', '#a8b4c4'), dir=(0, 0, .3, 1))
    i.line('M30,42A9,9 0 0 1 44,35.5', '#fff', 1.6)
def keepass(i):
    i.shape('M14,28V18A15,15 0 0 1 44,18V28H37V19A8,8 0 0 0 21,19V28Z', STEEL, dir=(0, 0, 1, 0))
    i.shape(box(8, 27, 42, 31), GOLD, dir=(0, 0, 1, .4)); i.line('M10.5,29.5H47', '#fff', 1.5, .8)
    i.line('M10,37H48M10,48H48', '#6a4204', .8, .55)
    i.fill(circ(29, 40, 4), INK); i.fill('M27.4,41H30.6L32,51H26Z', INK)
    i.shape('M52,36A7,7 0 1 0 49,49L49,60L52,62L55,59L53,56L55,53L53,50A7,7 0 0 0 52,36ZM50,39A2,2 0 1 1 50,43A2,2 0 1 1 50,39Z', STEEL, 1.2)
def audacity(i):
    i.line('M11,36C9,0 53,0 51,36', INK, 7.5); i.line('M11,36C9,1 53,1 51,36', '#7b818a', 4.7); i.line('M10.4,30C11,3.5 40,3 47,17', '#fff', 1.3, .85)
    i.shape(box(13, 27, 36, 26), DARK, 1.2)
    i.line('M15,40H18L20,35L23,46L26,30L29,50L32,33L35,45L38,36L41,42L43,40H47', '#4ff04a', 1.6)
    i.shape('M5,31Q5,28 8,28H14Q18,28 18,32V50Q18,54 14,54H8Q5,54 5,51Z', BLUE, dir=(0, 0, 1, .3))
    i.shape('M44,32Q44,28 48,28H54Q57,28 57,31V51Q57,54 54,54H48Q44,54 44,50Z', BLUE, dir=(0, 0, 1, .3))
    i.line('M8,31V50M47,32V49', '#fff', 1.4, .7)
def telegram(i):
    i.shape('M3,30L60,6L22,38Z', ('#ffffff', '#f4f7fa', '#c3d4e4')); i.shape('M22,38L60,6L29,44L24,58Z', ('#8fc8ee', '#3d9ad8', '#1a5c9e'))
    i.shape('M29,44L60,6L48,54Z', ('#ffffff', '#e4eaf0', '#a8b8c8')); i.line('M7,30L52,11', '#fff', 1.4)
    i.line('M24,58L36,47.5', INK, 1)
def mpv(i):
    i.shape('M4,12L48,4V46L4,54Z', DARK)
    for k in range(6):
        x = 7+k*7; y = 14-(x-4)*8/44
        i.fill(f'M{x},{y:.1f}l3.6,-.65v3.6l-3.6,.65Z', '#f4f4f0'); i.fill(f'M{x},{y+33.4:.1f}l3.6,-.65v3.6l-3.6,.65Z', '#f4f4f0')
    i.shape('M7,20.6L45,13.7V36.5L7,43.4Z', TEAL, 1, False); i.line('M8.4,22L43.6,15.6', '#fff', 1.2, .7)
    i.shape(circ(43, 44, 16), PURPLE, ball=True); i.shape('M38,35.5L53,44L38,52.5Z', PAPER, 1.1, False)
def missioncenter(i):
    i.shape('M16,50H42L47,60H11Z', PAPER, dir=(0, 0, 0, 1)); i.shape('M7,5H52L56,9V50H7Z', PAPER)
    i.shape(box(12, 10, 37, 31), ('#0c3a30', '#04180f'), 1.1, False)
    i.line('M12,18H49M12,26H49M12,34H49M21,10V41M31,10V41M40,10V41', '#1f7a4a', .7)
    i.line('M13,32L18,30L22,34L26,18L30,37L34,24L38,28L42,14L48,22', '#5cff50', 2)
    i.fill(box(44, 44, 5, 2.4), '#3fd03a'); i.line('M14,45.5H30', '#8a7a58', 1.4); i.line('M9,7.5H51', '#fff', 1.4)
def firefox(i):
    i.shape(circ(32, 32, 24), BLUE, ball=True)
    i.fill('M24,13Q34,9 40,14L36,20L40,25L33,31L26,27L20,29L17,22Z', '#4fae3a'); i.fill('M38,34L46,32L49,38L42,50L37,46Z', '#4fae3a')
    i.shape('M8,18Q9,9 14,5Q15,11 21,13Q14,19 16,28Q18,42 31,45Q42,47 49,38Q53,31 49,20Q62,30 58,44Q51,61 33,61Q12,60 6,42Q3,29 8,18Z', ORANGE, dir=(0, 0, .5, 1))
    i.fill('M58,44Q51,61 33,61Q27,61 21,58Q34,58 42,52Q46,53 58,44Z', '#fff4d8', .85)
    i.line('M10,20Q5,33 11,43', '#fff', 1.6, .75); i.fill(circ(13.5, 19, 1.4), INK)
def calibre(i):
    for y, c, dx in ((43, RED, 0), (29, GREEN, 5), (15, BLUE, 1)):
        i.shape(f'M{5+dx},{y}L{37+dx},{y+5}L{54+dx},{y-3}V{y+8}L{37+dx},{y+16}L{5+dx},{y+11}Z', c, dir=(0, 0, .3, 1))
        i.shape(f'M{37+dx},{y+6.5}L{54+dx},{y-1.5}V{y+6.5}L{37+dx},{y+14.5}Z', PAPER, .8, False)
        i.shape(f'M{5+dx},{y}L{22+dx},{y-8}L{54+dx},{y-3}L{37+dx},{y+5}Z', c, 1.2, False); i.line(f'M{8+dx},{y+1.8}L{36+dx},{y+6.2}', '#fff', 1.2, .7)
        i.line(f'M{12+dx},{y+1.6}v10M{16+dx},{y+2.2}v10', '#ffe070', 1.3)
def digikam(i):
    i.shape('M19,16L23,8H39L43,16Z', STEEL); i.shape('M4,18Q4,15 7,15H55Q58,15 58,18V50Q58,53 55,53H7Q4,53 4,50Z', STEEL)
    i.shape(box(4, 24, 54, 20), DARK, 1, False); i.line('M7,17.5H55', '#fff', 1.4)
    i.shape(circ(31, 34, 16), STEEL); i.shape(circ(31, 34, 11.5), ('#7fc8f0', '#1a4a8a', '#04102c'), 1.2, False, ball=True)
    i.fill('M23,30Q25,25 31,25Q28,29 27,34Z', '#fff', .8); i.fill(circ(36, 39, 2), '#c080ff', .7)
    i.shape(box(47, 18, 8, 4.5), GOLD, .8, False); i.shape(box(8, 11.5, 8, 3.5), RED, 1, False)
def lutris(i):
    i.line('M32,22C30,10 44,16 42,4', INK, 4.2); i.line('M32,22C30,10 44,16 42,4', '#7b818a', 2)
    i.shape('M16,20H47Q56,20 59,38Q62,55 53,56Q47,56 42,46H21Q16,56 10,56Q1,55 4,38Q7,20 16,20Z', STEEL, dir=(0, 0, .3, 1))
    i.line('M8,34Q10,23 17,22.6H46', '#fff', 1.6)
    i.shape('M16,26H21V30H25V35H21V39H16V35H12V30H16Z', DARK, .9, False)
    for x, y, c in ((45, 27, GOLD), (51, 33, RED), (45, 39, GREEN), (39, 33, BLUE)): i.shape(circ(x, y, 3.2), c, .9, False, ball=True)
    i.fill(box(28, 36, 3, 2), INK); i.fill(box(33, 36, 3, 2), INK)
def spotify(i):
    i.shape(circ(28, 34, 25), DARK, ball=True)
    for r in (21.5, 18.5, 15.5): i.line(circ(28, 34, r), '#8a9098', .7, .6)
    i.fill('M28,34L10,18A24,24 0 0 1 20,11.4Z', '#fff', .3); i.fill('M28,34L46,50A24,24 0 0 1 36,56.6Z', '#fff', .18)
    i.shape(circ(28, 34, 10), GREEN, 1, False, ball=True); i.fill(circ(28, 34, 2), INK)
    i.shape('M40,8L59,4V38A6,5 0 1 1 55,33.4V13L44,15.4V43A6,5 0 1 1 40,38.4Z', GOLD, 1.3)

ICONS = {'md.obsidian.Obsidian': obsidian, 'com.nextcloud.desktopclient.nextcloud': nextcloud, 'keepass': keepass, 'audacity': audacity,
         'org.telegram.desktop': telegram, 'mpv': mpv, 'io.missioncenter.MissionCenter': missioncenter, 'firefox': firefox,
         'calibre-gui': calibre, 'digikam': digikam, 'net.lutris.Lutris': lutris, 'spotify-client': spotify}
if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'probe')
    for name, draw in ICONS.items():
        i = Icon(); draw(i); open(f'{out}/{name}.svg', 'w').write(i.svg())
