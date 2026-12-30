"""Startmenü-Symbole im KDE-Classic-Schema. Bausteine oben, Motive darunter."""
from probe import *
from probe import ICONS as PROBE
import math

WOOD = ('#ffd8a0', '#b8722c', '#5a2c08'); SKIN = ('#fff0d8', '#e8b888', '#a06838')
GLASS = ('#ffffff', '#cfe8f4', '#7fa8c0'); BLACK = ('#4a4f56', '#1c1f23', '#000000')

def poly(*p): return 'M' + 'L'.join(f'{x:.2f},{y:.2f}' for x, y in p) + 'Z'
def rr(x, y, w, h, r): return f'M{x+r},{y}H{x+w-r}A{r},{r} 0 0 1 {x+w},{y+r}V{y+h-r}A{r},{r} 0 0 1 {x+w-r},{y+h}H{x+r}A{r},{r} 0 0 1 {x},{y+h-r}V{y+r}A{r},{r} 0 0 1 {x+r},{y}Z'
def ell(x, y, a, b): return f'M{x-a},{y}A{a},{b} 0 1 1 {x+a},{y}A{a},{b} 0 1 1 {x-a},{y}Z'
def cog(x, y, r, n=8):
    p = []
    for k in range(n):
        for a, q in ((-.3, .76), (-.2, 1), (.2, 1), (.3, .76)):
            t = 2*math.pi*(k+a)/n; p.append((x+r*q*math.cos(t), y+r*q*math.sin(t)))
    return poly(*p)
class at:
    """with at(i, x, y, s, r): zeichnet einen Baustein versetzt, skaliert und gedreht."""
    def __init__(s, i, x, y, k=1, r=0): s.i, s.t = i, f'translate({x},{y}) rotate({r}) scale({k})'
    def __enter__(s): s.i.body.append(f'<g transform="{s.t}">')
    def __exit__(s, *_): s.i.body.append('</g>')

# --- Bausteine -------------------------------------------------------------
def monitor(i, scr=BLACK):
    i.shape('M22,46H40L43,56H19Z', PAPER); i.shape(rr(4, 5, 54, 42, 3), PAPER); i.shape(box(9, 10, 44, 31), scr, 1.1, False); i.line('M7,7.5H54', '#fff', 1.4)
def window(i, c=BLUE):
    i.shape(box(5, 8, 52, 46), PAPER); i.shape(box(5, 8, 52, 10), c, 1.2, False, (0, 0, 1, 0)); i.line('M7,10H54', '#fff', 1, .7)
    for x in (44, 50): i.shape(box(x, 10.5, 4.5, 4.5), STEEL, .8, False)
def sheet(i, c=PAPER): i.shape('M9,4H39L51,16V60H9Z', c); i.shape('M39,4V16H51', STEEL, 1.1, False); i.line('M11,6V57', '#fff', 1.2)
def lines(i, y0=22, n=6, x=15, w=29): i.line(''.join(f'M{x},{y0+k*6}h{w if k % 3 else w-8}' for k in range(n)), '#7b818a', 1.6)
def book(i, c=BLUE): i.shape('M8,10L16,4H54V52L46,60H8Z', PAPER); i.shape('M6,9H46V60H6Z', c); i.shape('M6,9L14,3H54L46,9Z', c, 1.2, False); i.line('M13,10V59', INK, 1, .5); i.line('M8,11.5H44M15.5,13V57', '#fff', 1.2, .6)
def crate(i, c=('#fff4cc', '#e0bc78', '#8a6428')):
    i.shape('M4,20L30,28V60L4,50Z', c); i.shape('M30,28L56,18V48L30,60Z', c[1:] + ('#6a4818',), 1.4); i.shape('M4,20L30,10L56,18L30,28Z', (c[0], c[1]), 1.4, False); i.line('M17,15L43,23V54', '#8a6428', 2.4, .55); i.line('M6,21.5L30,29', '#fff', 1.2, .8)
def lens(i): i.shape('M15,15L30,28L26,32L12,18Z', WOOD, 1.3); i.shape(circ(10, 10, 12), STEEL, 1.4); i.shape(circ(10, 10, 9), GLASS, 1, False, ball=True); i.fill('M3,9Q5,3 11,3Q8,6 7,11Z', '#fff', .9)
def pencil(i): i.shape('M0,0L5,-14V-38H-5V-14Z', ORANGE, 1.2, dir=(0, 0, 1, 0)); i.shape('M0,0L5,-14H-5Z', SKIN, 1, False); i.fill('M0,0L1.8,-5H-1.8Z', INK); i.shape(box(-5, -43, 10, 6), RED, 1, False)
def gear(i, c=STEEL, r=15): i.shape(cog(0, 0, r), c, 1.3); i.shape(circ(0, 0, r*.32), DARK, 1, False)
def stick(i, c=BLUE): i.shape(box(-7, -26, 14, 14), STEEL, 1.2); i.fill(box(-4, -22, 3, 4), INK); i.fill(box(1, -22, 3, 4), INK); i.shape(rr(-10, -13, 20, 36, 3), c, 1.4, dir=(0, 0, 1, .3)); i.line('M-7.5,-9V18', '#fff', 1.4, .7)
def disc(i, r=24): i.shape(circ(0, 0, r), ('#ffffff', '#c8d0d8', '#8a94a0')); i.fill(f'M0,0L{-r*.8:.1f},{-r*.5:.1f}A{r-1},{r-1} 0 0 1 {-r*.3:.1f},{-r*.9:.1f}Z', '#80e0ff', .6); i.fill(f'M0,0L{r*.8:.1f},{r*.5:.1f}A{r-1},{r-1} 0 0 1 {r*.3:.1f},{r*.9:.1f}Z', '#ffb0f0', .6); i.shape(circ(0, 0, r*.28), STEEL, 1, False); i.shape(circ(0, 0, r*.11), BLACK, .8, False)
def globe(i, r=24): i.shape(circ(0, 0, r), BLUE, ball=True); k = r/24; i.fill(poly(*[(x*k, y*k) for x, y in ((-14, -15), (-2, -19), (6, -14), (2, -8), (6, -3), (-1, 3), (-8, -1), (-14, 1), (-19, -6))]), '#4fae3a'); i.fill(poly(*[(x*k, y*k) for x, y in ((5, 5), (14, 3), (18, 8), (10, 18), (5, 14))]), '#4fae3a'); i.fill(ell(-8*k, -13*k, 7*k, 4*k), '#fff', .35)
def film(i): i.shape(box(0, 0, 44, 32), DARK); [i.fill(box(3+k*7, y, 3.6, 3.6), '#f4f4f0') for k in range(6) for y in (2, 26.4)]; i.shape(box(3, 8, 38, 16), TEAL, .9, False); i.line('M4.5,9.5H39', '#fff', 1, .7)
def play(i, c=ORANGE, r=15): i.shape(circ(0, 0, r), c, ball=True); i.shape(poly((-r*.3, -r*.5), (r*.58, 0), (-r*.3, r*.5)), PAPER, 1, False)
def arrow_down(i, c=GREEN): i.shape('M-6,-14H6V0H14L0,15L-14,0H-6Z', c); i.line('M-4,-12V1', '#fff', 1.4, .7)
def flame(i): i.shape('M0,-20Q14,-8 12,6Q10,16 0,16Q-11,16 -12,5Q-12,-3 -6,-8Q-5,-2 -2,-2Q3,-9 0,-20Z', ORANGE, dir=(0, 1, 0, 0)); i.fill('M1,-2Q7,5 5,10Q3,14 -1,14Q-6,13 -5,7Q-1,7 1,-2Z', '#fff4a0')
def shield(i, c=BLUE): i.shape('M0,-26Q11,-19 22,-20Q24,14 0,28Q-24,14 -22,-20Q-11,-19 0,-26Z', c); i.line('M-19,-17Q-20,10 -4,22', '#fff', 1.5, .6)
def mic(i): i.shape('M-3,10H3V24H12V28H-12V24H-3Z', STEEL, 1.2); i.line('M-13,-4V0A13,13 0 0 0 13,0V-4', INK, 4); i.line('M-13,-4V0A13,13 0 0 0 13,0V-4', '#a4aab2', 1.8); i.shape(rr(-8, -28, 16, 34, 8), STEEL, dir=(0, 0, 1, 0)); i.line('M-7,-18H7M-7,-13H7M-7,-8H7', INK, .9, .6)
def photo(i): i.shape(box(0, 0, 40, 32), PAPER); i.shape(box(3, 3, 34, 26), BLUE, .9, False, (0, 1, 0, 0)); i.shape(circ(11, 10, 4), GOLD, .8, False, ball=True); i.shape('M3,29V24L14,15L22,22L28,18L37,26V29Z', GREEN, .9, False)
def cam(i): i.shape(rr(-20, -14, 40, 28, 4), STEEL); i.shape(circ(0, 0, 11), ('#7fc8f0', '#1a4a8a', '#04102c'), 1.3, False, ball=True); i.fill('M-7,-2Q-5,-7 0,-8Q-3,-4 -4,1Z', '#fff', .85)
def knobs(i, col=(RED, GOLD, GREEN, BLUE), hs=(30, 18, 38, 24)):
    i.shape(rr(5, 6, 52, 50, 3), STEEL); i.line('M8,8.5H54', '#fff', 1.4)
    for k, (c, h) in enumerate(zip(col, hs)): x = 13+k*12; i.line(f'M{x},14V48', INK, 3); i.shape(rr(x-4.5, h, 9, 7, 1.5), c, 1.1)
def bubble(i, c=GREEN): i.shape('M31,5A26,23 0 1 1 20,49L8,59L12,43A26,23 0 0 1 31,5Z', c); i.line('M10,24Q14,10 30,8', '#fff', 1.8, .7)
def chip(i):
    for k in range(4): i.line(f'M{16+k*10},6V56M6,{16+k*10}H56', INK, 4); i.line(f'M{16+k*10},7V55M7,{16+k*10}H55', '#e8b020', 1.8)
    i.shape(rr(11, 11, 40, 40, 2), DARK); i.line('M13.5,48V13.5H48', '#fff', 1.2, .5)
def cylinder(i, c=BLUE):
    i.shape('M8,14V48A21,8 0 0 0 50,48V14Z', c, dir=(0, 0, 1, 0)); i.line('M8,26A21,8 0 0 0 50,26M8,37A21,8 0 0 0 50,37', INK, 1.1); i.shape(ell(29, 14, 21, 8), (c[0], c[1]), 1.3, False)
def glyph(i, d, c, w=6): i.line(d, INK, w+2.6); i.line(d, c, w)
def spin(i, c='#3fae3a'): glyph(i, 'M-11,-3A11,11 0 0 1 9,-6M11,3A11,11 0 0 1 -9,6', c, 3.4); i.shape('M4,-4L14,-13V-1Z', GREEN, 1, False); i.shape('M-4,4L-14,13V1Z', GREEN, 1, False)

# --- Motive ----------------------------------------------------------------
D = {}
def ic(*names):
    def f(fn):
        for n in names: D[n] = fn
        return fn
    return f

@ic('Alacritty')
def _(i):
    monitor(i); i.line('M13,15L18,19L13,23', '#e4e6e9', 2)
    with at(i, 38, 30, 1.15): flame(i)
@ic('AppImageLauncher')
def _(i):
    crate(i)
    with at(i, 43, 19, .95, 180): arrow_down(i, BLUE)
@ic('CMakeSetup')
def _(i): i.shape('M31,4L4,57L33,38Z', BLUE); i.shape('M31,4L58,57L36,46L33,38Z', RED); i.shape('M4,57L33,38L36,46L58,57Z', GREEN)
@ic('Zoom')
def _(i): i.shape('M40,28L58,16V50L40,38Z', BLUE); i.shape(rr(4, 16, 38, 34, 5), BLUE); i.shape(circ(15, 11, 8), DARK, ball=True); i.shape(circ(32, 11, 8), DARK, ball=True); i.shape(circ(23, 33, 9), STEEL, 1.1, False); i.shape(circ(23, 33, 5), BLACK, 1, False, ball=True); i.line('M8,19H37', '#fff', 1.5, .7)
def palette(i):
    i.shape('M6,34Q4,12 30,8Q56,8 58,28Q58,38 46,37Q38,37 40,45Q42,56 28,56Q8,54 6,34Z', WOOD)
    for x, y, c in ((17, 28, RED), (26, 18, GOLD), (39, 16, GREEN), (49, 25, BLUE), (17, 40, PURPLE)): i.shape(circ(x, y, 4.2), c, 1, False, ball=True)
def brush(i): i.shape('M-3,-46H3L4,-14H-4Z', BLUE, 1.2, dir=(0, 0, 1, 0)); i.shape(box(-4.5, -15, 9, 7), STEEL, 1.1, False); i.shape('M-4.5,-8H4.5Q6,2 0,10Q-6,2 -4.5,-8Z', RED, 1.2)
@ic('ai.storyteller.artcraft-launcher')
def _(i): palette(i); i.shape(poly(*[(46+(14 if k % 2 == 0 else 6)*math.sin(k*math.pi/5), 46-(14 if k % 2 == 0 else 6)*math.cos(k*math.pi/5)) for k in range(10)]), GOLD)
@ic('krita')
def _(i):
    palette(i)
    with at(i, 28, 48, 1, 38): brush(i)
@ic('akonadiconsole')
def _(i):
    cylinder(i)
    with at(i, 26, 28, .55): monitor(i); i.line('M14,17L21,23L14,29M25,30H34', '#50ff50', 3)
@ic('anydesk')
def _(i): monitor(i, BLUE); i.shape('M22,14L34,25.5L22,37L10.5,25.5Z', RED, 1.2); i.shape('M39,14L51,25.5L39,37L33,31L38.5,25.5L33,20Z', RED, 1.2)
@ic('appimagekit_18c5f5c3fa7b480ef3a6a9ec205c7d70_clairvoyance', 'appimagekit_d198e9fd8c09f5664892703d4eb76dcd_clairvoyance')
def _(i): i.shape('M14,48H46L52,60H8Z', GOLD); i.shape(circ(30, 28, 23), PURPLE, ball=True); i.fill('M12,24Q16,10 30,9Q20,15 17,28Z', '#fff', .75); i.shape(poly(*[(34+(9 if k % 2 == 0 else 3)*math.sin(k*math.pi/4), 31-(9 if k % 2 == 0 else 3)*math.cos(k*math.pi/4)) for k in range(8)]), PAPER, .9, False)
@ic('appimagekit_348bcda8d5a8796998cc439112f3a1fa_tolaria', 'tolaria')
def _(i): book(i, TEAL); i.shape('M17,46L27,24L32,32L35,27L43,46Z', STEEL, 1.1, False); i.fill('M23,33L27,24L31,31L27,34Z', '#fff'); i.line('M17,50H43M20,54H40', '#c8f4f4', 1.6)
@ic('designer')
def _(i):
    window(i); i.shape(box(11, 24, 18, 8), STEEL, 1, False); i.shape(box(11, 37, 18, 8), PAPER, 1, False)
    with at(i, 32, 50, .95, 35): pencil(i)
@ic('linguist')
def _(i): i.shape('M4,8H36V34H20L12,42V34H4Z', BLUE); glyph(i, 'M13,28L20,13L27,28M16,23.5H24', '#fff', 2.4); i.shape('M27,26H59V52H51V60L43,52H27Z', GOLD); i.line('M34,33H52M43,30V33M50,33Q47,43 35,48M37,36Q42,44 51,48', INK, 2.2)
@ic('qdbusviewer')
def _(i):
    i.shape('M5,14Q5,9 10,9H49Q56,9 57,18L58,34V48H5Z', RED)
    for x in (9, 21, 33): i.shape(box(x, 15, 10, 12), GLASS, 1, False)
    i.shape('M45,15H51Q54,16 54.5,27H45Z', GLASS, 1, False); i.line('M7,33H57', '#ffe070', 2.4)
    for x in (17, 45): i.shape(circ(x, 49, 8), DARK, ball=True); i.shape(circ(x, 49, 3.4), STEEL, .9, False)
@ic('audacious')
def _(i): i.shape(circ(31, 32, 26), ORANGE, ball=True); i.fill('M10,27Q14,11 31,9Q19,16 16,31Z', '#fff', .6); glyph(i, 'M26,44V19L42,15V39', '#fff', 3.4); i.shape(ell(22.5, 44, 6, 4.6), PAPER, 1.2, False); i.shape(ell(38.5, 39, 6, 4.6), PAPER, 1.2, False)
@ic('balena-etcher')
def _(i):
    with at(i, 26, 34, 1.05, -20): stick(i, GREEN)
    i.shape('M47,6L34,32H44L38,58L58,26H47L56,6Z', GOLD)
@ic('ventoy')
def _(i):
    with at(i, 24, 34, 1.1, -20): stick(i, BLUE)
    with at(i, 45, 42, .85): disc(i, 18)
@ic('bitwarden', 'bitwarden-tray')
def _(i):
    with at(i, 31, 31, 1.08): shield(i); i.shape('M0,-14A7,7 0 0 1 3,-1V4H7V8H3V11H8V15H-3V-1A7,7 0 0 1 0,-14ZM0,-10A2.5,2.5 0 1 0 0,-5A2.5,2.5 0 1 0 0,-10Z', GOLD, 1.2, False)
@ic('brave-desktop')
def _(i):
    with at(i, 31, 31, 1.08): shield(i, ORANGE); globe(i, 12.5)
@ic('bleachbit')
def _(i): i.shape('M46,3L51,6L33,32L28,29Z', WOOD); i.shape('M23,25L39,35L36,41L19,31Z', RED); i.shape('M19,31L36,41Q32,55 22,60L4,49Q14,43 19,31Z', GOLD); i.line('M22,36L10,51M27,39L16,55M32,41L23,57', '#8a5a04', 1.3); i.shape(circ(47, 45, 6), GLASS, 1, ball=True); i.shape(circ(55, 34, 4), GLASS, 1, ball=True); i.shape(circ(42, 56, 3.4), GLASS, 1, ball=True)
@ic('btop')
def _(i):
    monitor(i)
    for k, (h, c) in enumerate(((12, '#50e050'), (20, '#50e050'), (25, '#ffd020'), (15, '#50e050'), (28, '#ff4030'), (18, '#ffd020'), (9, '#50e050'))): i.fill(box(12.5+k*5.6, 39-h, 4, h), c)
def hdd(i): i.shape('M4,24L16,8H46L58,24V50H4Z', STEEL); i.shape(box(4, 24, 54, 26), ('#e4e6e9', '#a4aab2', '#5c6168'), 1.4, False); i.line('M6,26H56', '#fff', 1.4); i.line('M10,33H34M10,38H34M10,43H34', INK, 1.3, .6); i.shape(circ(50, 43, 2.4), GREEN, .8, False)
@ic('btrfs-assistant')
def _(i): hdd(i); i.shape('M31,34Q28,14 47,5Q62,3 58,16Q53,33 36,29L34,37Z', GREEN); i.line('M35,29L51,12', '#d0ffc0', 1.4)
@ic('ca.desrt.dconf-editor', 'org.xfce.settings.editor')
def _(i):
    sheet(i); lines(i)
    with at(i, 43, 45, 1): gear(i)
@ic('cachy-update-blue')
def _(i):
    crate(i, ('#d8f0ff', '#6ab4e0', '#1a5c9e'))
    with at(i, 43, 42, 1.15): spin(i)
@ic('cachyos-pi')
def _(i):
    crate(i, ('#d8f4f0', '#5ac0b0', '#0e5560'))
    with at(i, 30, 17, .95): arrow_down(i)
@ic('org.cachyos.KernelManager')
def _(i):
    chip(i)
    with at(i, 31, 31, 1): gear(i, GOLD)
@ic('org.cachyos.scx-manager')
def _(i): chip(i); i.shape(circ(31, 31, 14), PAPER, 1.3, False, ball=True); i.line('M31,20V22M42,31H40M31,42V40M20,31H22', INK, 1.5); i.line('M31,31V23M31,31L37,35', '#c01810', 2.2)
@ic('org.cachyos.hello')
def _(i): bubble(i, TEAL); i.shape(circ(24, 22, 3.6), PAPER, 1, False); i.shape(circ(39, 22, 3.6), PAPER, 1, False); i.fill(circ(25, 23, 1.7), INK); i.fill(circ(40, 23, 1.7), INK); glyph(i, 'M20,33Q31,43 43,33', '#fff', 2.4)
@ic('caja-actions')
def _(i):
    i.shape('M6,16L12,8H50L46,16Z', STEEL); i.shape('M46,16L50,8V50L46,58Z', DARK); i.shape(box(6, 16, 40, 42), STEEL)
    for y in (20, 39): i.shape(box(10, y, 32, 15), STEEL, 1, False); i.shape(box(20, y+5, 12, 4), DARK, .9, False)
    with at(i, 45, 45, .95): gear(i, GOLD)
@ic('calibre-ebook-edit')
def _(i):
    book(i, BLUE)
    with at(i, 26, 54, 1.05, 35): pencil(i)
def open_book(i): i.shape('M3,16Q18,8 31,16Q44,8 59,16V54Q44,46 31,54Q18,46 3,54Z', RED); i.shape('M6,12Q19,5 31,13V50Q19,42 6,49Z', PAPER, 1.1, False); i.shape('M56,12Q43,5 31,13V50Q43,42 56,49Z', PAPER, 1.1, False); i.line('M11,18Q19,14 26,18M11,25Q19,21 26,25M11,32Q19,28 26,32M36,18Q43,14 51,18M36,25Q43,21 51,25', '#7b818a', 1.4)
@ic('calibre-viewer')
def _(i):
    open_book(i)
    with at(i, 34, 30, .9): lens(i)
@ic('org.xfce.Dictionary')
def _(i): open_book(i); glyph(i, 'M12,41L18.5,24L25,41M14.5,36H22.5', '#d02010', 2); glyph(i, 'M38,41V24H43Q49,25 44,32Q51,33 47,40Q45,41 38,41M38,32H44', '#2a6cc0', 2)
@ic('chrome-eakaohfifianijfhiinjjoeamoopjmcc-Default')
def _(i): i.shape('M8,42A12,12 0 0 1 11,20A17,17 0 0 1 43,16A14,14 0 0 1 50,42Z', ('#ffffff', '#f0f4f8', '#a8b4c4')); glyph(i, 'M24,28L33,21V55', '#2a6cc0', 6.5); i.line('M30,26V54', '#c4ecff', 1.3)
@ic('claude-desktop')
def _(i):
    bubble(i, PAPER)
    i.shape(poly(*[(31+(17 if k % 2 == 0 else 6)*math.sin(k*math.pi/10), 28-(17 if k % 2 == 0 else 6)*math.cos(k*math.pi/10)) for k in range(20)]), ('#ffd8b8', '#e07a48', '#8a3010'), 1.2, False)
@ic('com.github.tchx84.Flatseal')
def _(i): crate(i, ('#d8f0ff', '#6ab4e0', '#1a5c9e')); i.line('M36,38V33A7,7 0 0 1 50,33V38', INK, 5.6); i.line('M36,38V33A7,7 0 0 1 50,33V38', '#c3c7cd', 3); i.shape(box(32, 38, 22, 19), GOLD); i.fill(circ(43, 45.5, 2.6), INK); i.fill(box(42, 46, 2, 6), INK)
@ic('com.github.wwmm.easyeffects')
def _(i): knobs(i, (BLUE, GREEN, GOLD, RED), (36, 26, 17, 29))
@ic('org.pulseaudio.pavucontrol')
def _(i): knobs(i, (GREEN,)*4, (17, 24, 31, 24)); i.shape('M28,40H35L45,31V59L35,50H28Z', BLUE); glyph(i, 'M50,38Q54,45 50,52', '#3d9ad8', 2.4)
@ic('com.heroicgameslauncher.hgl')
def _(i):
    with at(i, 31, 33, 1): shield(i, RED)
    with at(i, 31, 33, 1, 40): i.shape('M0,-32L4,-26V10H-4V-26Z', STEEL); i.shape(box(-11, 10, 22, 4.5), GOLD, 1.1); i.shape(box(-2.5, 14, 5, 10), WOOD, 1.1); i.shape(circ(0, 26, 3.4), GOLD, 1)
def android(i): i.shape('M12,24A19,18 0 0 1 50,24Z', GREEN); i.line('M19,9L15,3M43,9L47,3', INK, 3); i.fill(circ(22, 16, 2.2), '#fff'); i.fill(circ(40, 16, 2.2), '#fff'); i.shape(rr(3, 27, 7, 21, 3.5), GREEN); i.shape(rr(52, 27, 7, 21, 3.5), GREEN); i.shape(rr(19, 45, 8, 16, 3.5), GREEN); i.shape(rr(35, 45, 8, 16, 3.5), GREEN); i.shape(rr(12, 27, 38, 25, 3), GREEN); i.line('M15,30H46', '#fff', 1.4, .7)
@ic('waydroid')
def _(i): android(i)
@ic('com.jaoushingan.WaydroidHelper')
def _(i):
    android(i)
    with at(i, 45, 45, .95): gear(i)
@ic('com.obsproject.Studio')
def _(i):
    i.shape(circ(31, 32, 27), DARK, ball=True); i.shape(circ(31, 32, 22), BLACK, 1, False, ball=True)
    for a in (0, 120, 240):
        with at(i, 31, 32, 1, a): i.shape('M0,-19A10,10 0 0 1 8,-3Q2,-9 -8,-8A10,10 0 0 1 0,-19Z', STEEL, 1.1, False)
@ic('com.rtosta.zapzap')
def _(i): bubble(i); i.shape('M20,16Q24,13 27,18L28,23L25,26Q28,33 35,36L38,33L43,35Q48,38 44,42Q38,46 29,39Q18,30 17,21Q17,18 20,16Z', PAPER, 1.2, False)
@ic('czkawka-gui')
def _(i):
    with at(i, 0, 0, .75): sheet(i); lines(i)
    with at(i, 18, 14, .75): sheet(i); lines(i)
    with at(i, 32, 32, .9): lens(i)
@ic('darktable')
def _(i):
    i.shape(circ(31, 32, 27), DARK, ball=True)
    for k, c in enumerate((RED, ORANGE, GOLD, GREEN, BLUE, PURPLE)):
        with at(i, 31, 32, 1, k*60): i.shape('M-4,-7.5L4,-22.5A22.5,22.5 0 0 1 21,-9L4.4,-7.5Z', c, 1, False)
@ic('dsnote')
def _(i):
    sheet(i); lines(i)
    with at(i, 44, 35, .95): mic(i)
@ic('openwhisper')
def _(i):
    glyph(i, 'M8,24Q3,32 8,40M54,24Q59,32 54,40M15,27Q12,32 15,37M47,27Q50,32 47,37', '#3d9ad8', 2.4)
    with at(i, 31, 33, 1.05): mic(i)
@ic('eom', 'org.xfce.ristretto')
def _(i):
    with at(i, 4, 8, 1.2): photo(i)
    with at(i, 30, 30, 1): lens(i)
@ic('gwenview')
def _(i):
    with at(i, 6, 4, 1.1): photo(i)
    i.shape('M10,46Q31,24 56,46Q31,66 10,46Z', PAPER); i.shape(circ(33, 45, 9), BLUE, 1.2, False, ball=True); i.fill(circ(33, 45, 4), INK); i.fill(circ(30, 42, 2), '#fff')
@ic('showfoto')
def _(i):
    with at(i, 5, 5, 1.2, 0): photo(i)
    with at(i, 38, 44, .95): cam(i)
@ic('gmic_qt')
def _(i):
    with at(i, 4, 20, 1.15): photo(i)
    i.shape('M53,10L57,14L30,42L26,38Z', DARK); i.shape('M53,10L57,14L51,20L47,16Z', PAPER, 1, False)
    for x, y, r in ((40, 10, 7), (28, 14, 4.5), (52, 28, 5)): i.shape(poly(*[(x+(r if k % 2 == 0 else r*.35)*math.sin(k*math.pi/4), y-(r if k % 2 == 0 else r*.35)*math.cos(k*math.pi/4)) for k in range(8)]), GOLD, .9)
@ic('gimp')
def _(i):
    i.shape('M6,16L14,4L22,16Q32,11 42,16L51,5L57,18Q60,34 50,44Q40,52 24,50Q8,46 5,32Q4,22 6,16Z', ('#d8c0a0', '#8a7258', '#3c2c1c')); i.shape(ell(25, 24, 7, 8), PAPER, 1.2, False); i.shape(ell(41, 24, 6, 7.5), PAPER, 1.2, False); i.fill(circ(27, 26, 3), INK); i.fill(circ(40, 26, 3), INK)
    i.shape(ell(37, 38, 9, 6), BLACK, 1.2, False, ball=True); i.fill(ell(34, 35.5, 3, 1.5), '#fff', .7)
    with at(i, 9, 56, .9, 75): brush(i)
@ic('google-chrome')
def _(i):
    i.shape(circ(31, 32, 27), GOLD, ball=True); i.shape('M31,32L7.6,18.5A27,27 0 0 1 58,32L54,20H31Z', RED, 1.1, False); i.shape('M7.6,18.5A27,27 0 0 0 27,58.7L41,38L31,44L20.6,38Z', GREEN, 1.1, False)
    i.shape(circ(31, 32, 12.5), PAPER, 1.1, False); i.shape(circ(31, 32, 9.6), BLUE, 1.1, False, ball=True); i.line('M12,18Q19,8 31,7.5', '#fff', 1.8, .7)
@ic('google-earth-pro')
def _(i):
    with at(i, 31, 32, .95): globe(i)
    glyph(i, 'M10,46Q-2,56 14,54Q40,48 55,22Q62,8 48,14', '#c3c7cd', 2.2); i.shape(rr(44, 6, 10, 8, 1), GOLD, 1.1); i.shape(box(56, 7, 7, 6), BLUE, 1); i.shape(box(35, 7, 7, 6), BLUE, 1)
@ic('gvim')
def _(i): i.shape('M31,3L59,32L31,61L3,32Z', GREEN); i.line('M8,31L31,7', '#fff', 1.6, .6); i.shape('M10,12H30V18H27V34L41,18H37V12H56V18L26,52H19V18H10Z', STEEL, 1.3)
@ic('haruna')
def _(i):
    with at(i, 4, 6, 1.2): film(i)
    with at(i, 42, 43): play(i, RED)
@ic('org.xfce.parole')
def _(i):
    with at(i, 4, 6, 1.2): film(i)
    with at(i, 42, 43): play(i, BLUE)
@ic('mediathekview')
def _(i):
    glyph(i, 'M20,4L30,14L42,3', '#a4aab2', 1.8); i.shape(rr(4, 14, 54, 40, 4), WOOD); i.shape(rr(9, 19, 36, 29, 5), BLUE, 1.2, False); i.fill('M12,22H30L18,42H12Z', '#fff', .3)
    for y in (24, 33): i.shape(circ(51.5, y, 3), STEEL, .9, False)
    i.line('M48.5,41H55M48.5,45H55', INK, 1.3)
    with at(i, 27, 34, .72): play(i, GREEN)
@ic('kdenlive')
def _(i):
    with at(i, 4, 5, 1.2): film(i)
    i.shape('M24,18L28,17L46,47L41,49Z', STEEL, 1.2); i.shape('M50,18L46,17L28,47L33,49Z', STEEL, 1.2)
    for x in (27, 47): i.line(circ(x, 53, 5.5), INK, 5.4); i.line(circ(x, 53, 5.5), '#e0281a', 3)
@ic('io.github.Faugus.faugus-launcher')
def _(i): i.shape('M28,20H34V44H28Z', STEEL, 1.2, dir=(0, 0, 1, 0)); i.shape(circ(31, 14, 11), RED, ball=True); i.fill(ell(27, 9.5, 4, 2.6), '#fff', .7); i.shape('M10,40H52L58,58H4Z', DARK); i.shape(ell(31, 42, 9, 3.4), BLACK, 1, False); i.shape(ell(47, 48, 5, 3), GOLD, 1, False); i.line('M12,42H22', '#fff', 1.3, .6)
@ic('io.github.benjamimgois.goverlay')
def _(i):
    monitor(i); i.shape('M12,37A19,19 0 0 1 50,37Z', PAPER, 1.2, False)
    i.line('M16,34L20,35M22,24L25,27M31,20V24M40,24L37,27M46,34L42,35', INK, 1.4); glyph(i, 'M31,36L40,25', '#e0281a', 1.6); i.fill(circ(31, 36, 3), INK)
@ic('io.github.flattool.Warehouse')
def _(i):
    for x, y, c in ((16, 0, None), (0, 27, ('#d8f0ff', '#6ab4e0', '#1a5c9e')), (31, 27, ('#d8ffd0', '#6ac060', '#1a6a20'))):
        with at(i, x, y, .53): crate(i, *([c] if c else []))
@ic('java27-openjdk')
def _(i): glyph(i, 'M22,20Q16,14 23,9Q27,6 24,2M32,20Q26,14 33,9Q37,6 34,2', '#f08a1c', 2); i.line('M43,30Q58,28 54,38Q51,45 41,45', INK, 6); i.line('M43,30Q58,28 54,38Q51,45 41,45', '#e4e6e9', 3.4); i.shape('M10,24H46Q46,48 36,52H20Q10,48 10,24Z', PAPER); i.shape(ell(28, 24, 18, 4), ('#a86a32', '#5a2c08'), 1.2, False); i.shape(ell(28, 56, 23, 4.5), BLUE)
@ic('jhelioviewer')
def _(i): i.shape(poly(*[(31+(28 if k % 2 == 0 else 19)*math.sin(k*math.pi/12), 32-(28 if k % 2 == 0 else 19)*math.cos(k*math.pi/12)) for k in range(24)]), ORANGE); i.shape(circ(31, 32, 17), ('#ffffd0', '#ffc020', '#e06808'), 1.2, False, ball=True); i.fill(ell(37, 37, 4, 2.4), '#a03c04', .8); i.fill(ell(27, 41, 2.4, 1.5), '#a03c04', .8)
@ic('krusader_user')
def _(i):
    window(i); i.line('M31,18V54', INK, 1.4)
    for x in (9, 35):
        for k in range(4): i.shape(f'M{x},{23+k*7.4}h3l1,1h4v4h-8Z', BLUE, .7, False); i.line(f'M{x+11},{26+k*7.4}h7', '#7b818a', 1.4)
    with at(i, 46, 43, .6): shield(i, RED); i.line('M0,-16V18M-14,-6H14', '#fff', 6)
@ic('kvantum')
def _(i):
    for a in (0, 60, 120):
        with at(i, 31, 32, 1, a): i.line(ell(0, 0, 27, 10), INK, 4.4); i.line(ell(0, 0, 27, 10), '#3d9ad8', 2)
    i.shape(circ(31, 32, 7), RED, ball=True)
    for x, y in ((58, 32), (17.5, 8.6), (17.5, 55.4)): i.shape(circ(x, y, 3.6), GOLD, 1, ball=True)
@ic('micro')
def _(i):
    sheet(i); glyph(i, 'M19,50V24M19,37Q20,42 26,41Q32,40 32,34V24M32,34Q32,42 38,40', '#3fae3a', 4)
    with at(i, 38, 56, .9, 30): pencil(i)
@ic('octopi')
def _(i):
    for d in ('M20,36Q14,54 5,48', 'M25,40Q24,60 14,59', 'M37,40Q38,60 48,59', 'M42,36Q48,54 58,48'): glyph(i, d, '#e0281a', 5)
    i.shape('M31,4Q51,5 49,27Q48,42 31,44Q14,42 13,27Q11,5 31,4Z', RED, ball=True); i.fill(ell(23, 13, 6, 4), '#fff', .6)
    for x in (24, 38): i.shape(ell(x, 27, 5, 6), PAPER, 1.1, False); i.fill(circ(x+1, 28, 2.4), INK)
@ic('org.gnome.Cheese')
def _(i):
    i.shape('M4,34L42,12Q57,16 58,34Z', GOLD); i.shape(box(4, 34, 54, 20), GOLD, 1.4)
    for x, y, r in ((15, 43, 4.5), (28, 49, 3), (50, 43, 5), (40, 27, 3.6)): i.shape(circ(x, y, r), ('#a86a04', '#e8b020'), .9, False)
    with at(i, 31, 43, .75): cam(i)
@ic('org.gnome.DejaDup')
def _(i): i.shape(box(8, 54, 8, 6), DARK, 1.1); i.shape(box(44, 54, 8, 6), DARK, 1.1); i.shape(rr(4, 5, 52, 50, 3), STEEL); i.shape(rr(10, 11, 40, 38, 2), ('#e4e6e9', '#a4aab2', '#5c6168'), 1.2, False); i.shape(circ(30, 30, 12), STEEL, 1.3); i.line('M30,20V40M20,30H40M23,23L37,37M37,23L23,37', INK, 1.3); i.shape(circ(30, 30, 4), GOLD, 1, False, ball=True); i.line('M52,17V25M52,36V44', INK, 3)
@ic('org.gnome.Meld')
def _(i):
    with at(i, 0, 2, .62): sheet(i); lines(i)
    with at(i, 27, 2, .62): sheet(i); lines(i)
    i.shape('M6,44H18Q26,44 26,48V50H20L31,61L42,50H36V48Q36,44 44,44H56V36H44Q34,36 31,42Q28,36 18,36H6Z', GREEN, 1.3)
@ic('org.inkscape.Inkscape')
def _(i): i.shape('M31,4Q35,4 38,7L57,29Q62,36 53,38L44,39Q39,41 45,43Q50,46 43,48Q34,49 38,54Q36,61 30,57Q28,50 20,49Q13,47 19,43Q24,40 18,39L8,37Q1,35 5,29L24,7Q27,4 31,4Z', BLACK); i.fill('M31,7Q34,7 36,9.5L47,22L40,20L37,26L31,20L26,27L22,21L15,23L26,9.5Q28,7 31,7Z', '#fff'); i.fill('M31,7Q34,7 36,9.5L47,22L40,20L37,26L33,21Z', '#9ab0c8', .8)
def envelope(i): i.shape(box(-19, -12, 38, 26), PAPER); i.line('M-19,14L-4,0M19,14L4,0', INK, 1); i.shape('M-19,-12H19L0,4Z', PAPER, 1.2, False)
@ic('org.mozilla.Thunderbird')
def _(i):
    i.shape('M31,4Q56,3 59,29Q60,54 36,60Q14,62 5,44L12,45Q2,34 5,22L11,27Q10,9 31,4Z', BLUE, ball=True)
    with at(i, 34, 37, .95): envelope(i)
    i.shape('M11,27Q14,12 30,11Q42,11 46,20L56,24L45,27Q32,34 24,30Q14,30 14,42Q9,36 11,27Z', BLUE, 1.2); i.fill(circ(39, 19, 2), '#fff'); i.fill(circ(39.4, 19, 1.1), INK)
@ic('org.xfce.about')
def _(i): glyph(i, 'M50,44Q62,40 57,28Q54,20 60,14', '#d08a90', 2.4); i.shape('M4,42Q10,24 24,22Q46,20 52,40Q54,52 40,53H14Q3,50 4,42Z', STEEL); i.shape(circ(21, 21, 8.5), STEEL, ball=True); i.shape(circ(21, 21, 4.6), ('#ffd0d0', '#d08a90'), 1, False); i.shape(circ(32, 19, 6), STEEL, 1.2, ball=True); i.fill(circ(16, 36, 2.4), INK); i.shape(circ(5, 42, 3), RED, 1, False, ball=True); i.line('M12,43L2,50M14,46L7,54', INK, .9)
@ic('org.xfce.panel')
def _(i): monitor(i, BLUE); i.shape(box(9, 33, 44, 8), STEEL, 1.1, False); [i.shape(box(11+k*7, 35, 5, 4.4), c, .7, False) for k, c in enumerate((GREEN, GOLD, RED))]; i.shape(box(42, 35, 9, 4.4), BLACK, .7, False)
@ic('org.xfce.notes')
def _(i): i.shape('M8,8H54V42L40,58H8Z', ('#fffcc0', '#f8e050', '#c09810')); i.shape('M40,58V42H54Z', GOLD, 1.1, False); i.line('M15,24H46M15,31H46M15,38H36', '#8a6a04', 1.6); i.shape(circ(31, 10, 5), RED, 1.2, ball=True)
@ic('qv4l2', 'qvidcap')
def _(i): i.shape('M18,50H42L48,60H12Z', DARK); i.shape(box(27, 42, 6, 10), STEEL, 1.1); i.shape(circ(30, 25, 21), STEEL, ball=True); i.shape(circ(30, 25, 13), ('#7fc8f0', '#1a4a8a', '#04102c'), 1.3, False, ball=True); i.fill('M21,22Q23,15 30,14Q26,18 25,26Z', '#fff', .85); i.shape(circ(46, 9, 3), RED, 1, False, ball=True)
@ic('rustdesk')
def _(i):
    with at(i, 0, 0, .66): monitor(i, BLUE)
    with at(i, 22, 21, .66): monitor(i, BLUE)
    glyph(i, 'M44,6Q55,7 54,17M18,56Q7,55 8,44', '#3fae3a', 3); i.shape('M48,15H60L54,23Z', GREEN, 1); i.shape('M2,46H14L8,38Z', GREEN, 1)
@ic('slack')
def _(i):
    for a, c in ((0, BLUE), (90, GREEN), (180, GOLD), (270, RED)):
        with at(i, 31, 32, 1, a): i.shape(rr(-25, -13, 24, 10, 5), c); i.shape('M-13,-15V-22A5,5 0 0 1 -3,-22V-15Z', c, 1.2)
@ic('solaar')
def _(i): i.shape(rr(14, 12, 30, 48, 15), STEEL); i.line('M14,32H44M29,12V32', INK, 1.3); i.shape(rr(26, 18, 6, 10, 3), DARK, 1, False); i.line('M17,30V26Q18,18 24,15', '#fff', 1.6); glyph(i, 'M44,14Q49,10 47,4M50,18Q58,13 55,3', '#3fae3a', 2)
@ic('steam')
def _(i): i.shape(circ(31, 32, 27), ('#8ab4d8', '#1c3a5c', '#04101c'), ball=True); glyph(i, 'M23,42L41,24', '#a4aab2', 7); i.shape(circ(41, 24, 11), STEEL, 1.3, False); i.shape(circ(41, 24, 6), DARK, 1.1, False, ball=True); i.shape(circ(21, 43, 8.5), STEEL, 1.3, False); i.shape(circ(21, 43, 4), DARK, 1, False, ball=True); i.line('M10,20Q17,9 30,8', '#fff', 1.8, .6)
@ic('stock_xfburn')
def _(i):
    with at(i, 28, 34, 1): disc(i)
    with at(i, 44, 42, .95): flame(i)
@ic('synology-drive')
def _(i):
    i.shape('M10,8L28,13L32,9L46,13L50,18V54L10,44Z', STEEL); i.shape('M5,13L27,19L31,24L46,28V60L5,49Z', BLUE, dir=(0, 0, .3, 1)); i.line('M7,16L26,21.2L30,26L45,30', '#fff', 1.4, .7)
    with at(i, 43, 44, 1.2): spin(i)
@ic('synology-note-station')
def _(i):
    i.shape(rr(8, 8, 44, 52, 2), ('#fffcc0', '#f8e050', '#c09810')); i.line('M15,24H46M15,31H46M15,38H46M15,45H36', '#8a6a04', 1.5)
    for k in range(6): x = 14+k*6.6; i.line(f'M{x},4V13', INK, 3.4); i.line(f'M{x},4.5V12.5', '#c3c7cd', 1.6)
    with at(i, 36, 57, .95, 32): pencil(i)
@ic('visual-studio-code', 'vscode')
def _(i): i.shape('M42,4L57,11V53L42,60L20,39L10,47L4,43V21L10,17L20,25Z', BLUE); i.shape('M42,19V45L25,32Z', PAPER, 1.1, False); i.shape('M9,25V39L16,32Z', PAPER, 1.1, False); i.line('M43,6.5L55,12', '#fff', 1.6, .8)
@ic('vivaldi')
def _(i): i.shape(rr(5, 6, 52, 52, 16), RED, ball=True); i.line('M9,26Q9,11 25,10', '#fff', 1.8, .7); glyph(i, 'M20,24L31,44L41,26', '#fff', 6); i.shape(circ(42, 23, 6), PAPER, 1.2, False, ball=True)
@ic('vkcube', 'vkcubepp')
def _(i): i.shape('M31,4L57,16L31,29L5,16Z', ORANGE); i.shape('M5,16L31,29V60L5,46Z', RED); i.shape('M57,16L31,29V60L57,46Z', DARK); i.line('M7.5,18L30,29', '#fff', 1.4, .7); glyph(i, 'M11,30L17,46L25,37', '#fff', 2.6)
@ic('vlc')
def _(i): i.shape('M8,46H52L58,59H3Z', ORANGE); i.shape('M26,5Q30.5,2 35,5L48,49Q31,57 13,49Z', ORANGE, dir=(0, 0, 1, 0)); i.fill('M22.6,17H38.5L41.8,28Q31,32 19.2,28Z', '#fff'); i.fill('M16.3,38Q31,43 44.8,38L47.3,46.5Q31,54 13.8,46.5Z', '#fff'); i.fill('M35,17H38.5L41.8,28L37,29.4ZM39,40L44.8,38L47.3,46.5L40.5,49.5Z', '#a8b4c4', .8); i.line('M26,5Q30.5,2 35,5L48,49Q31,57 13,49Z', INK, 1.4)
def wineglass(i): i.shape('M28,38H34V54H44V59H18V54H28Z', GLASS, 1.3); i.shape('M15,4H47Q50,36 31,40Q12,36 15,4Z', GLASS); i.shape('M15,17Q31,21 47,17Q46,35 31,38Q16,35 15,17Z', ('#ff8090', '#b01030', '#500010'), 1, False); i.line('M18.5,7Q17.5,24 23,31', '#fff', 2, .8)
@ic('wine')
def _(i): wineglass(i)
@ic('winetricks')
def _(i):
    wineglass(i)
    with at(i, 45, 46, .9): gear(i)
@ic('xfce-sensors')
def _(i):
    i.shape('M20,10A9,9 0 0 1 38,10V36A14,14 0 1 1 20,36Z', GLASS); i.shape(circ(29, 46, 9.5), RED, 1.1, False, ball=True); i.shape('M26.4,20H31.6V40H26.4Z', RED, .9, False, (0, 0, 1, 0)); i.line('M42,14H50M42,20H47M42,26H50M42,32H47', INK, 1.8); i.line('M23,11V32', '#fff', 1.6)
@ic('yakuake')
def _(i): monitor(i, BLUE); i.shape(box(9, 10, 44, 18), BLACK, 1.1, False); i.line('M13,14L18,18L13,22M22,23H30', '#50ff50', 2); i.shape('M40,22H48V38H55L44,51L33,38H40Z', GOLD)

# Gleiches Motiv ist im Basisthema schon gezeichnet: nur verweisen.
ALIAS = {
 'applets-screenshooter': 'spectacle', 'org.xfce.screenshooter': 'spectacle', 'assistant': 'help-contents', 'atril': 'okular',
 'engrampa': 'ark', 'gparted': 'partitionmanager', 'gtk-select-color': 'preferences-desktop-color', 'hardinfo2': 'hwinfo', 'hwloc': 'cpu',
 'hypnotix': 'tv', 'klassy-settings': 'preferences-desktop-theme-windowdecorations', 'mate-desktop': 'computer',
 'mate-disk-usage-analyzer': 'kdf', 'mate-notification-properties': 'preferences-desktop-notification-bell',
 'mate-power-manager': 'preferences-system-power-management', 'mate-power-statistics': 'battery',
 'mate-session-properties': 'preferences-system-session-services', 'mate-system-log': 'utilities-log-viewer', 'mozo': 'preferences-desktop-menu-edit',
 'multimedia-volume-control': 'preferences-desktop-sound', 'org.gnome.Yelp': 'help-browser', 'org.kde.iconexplorer': 'preferences-desktop-icons',
 'org.remmina.Remmina': 'krfb', 'org.xfce.ScreenSaver': 'preferences-desktop-screensaver', 'org.xfce.appfinder': 'krunner',
 'org.xfce.filemanager': 'system-file-manager', 'org.xfce.mailreader': 'internet-mail', 'org.xfce.mousepad': 'accessories-text-editor',
 'org.xfce.notification': 'preferences-desktop-notification-bell', 'org.xfce.powermanager': 'preferences-system-power-management',
 'org.xfce.session': 'preferences-system-session-services', 'org.xfce.settings.accessibility': 'preferences-desktop-accessibility',
 'org.xfce.settings.appearance': 'preferences-desktop-theme-global', 'org.xfce.settings.color': 'preferences-desktop-color',
 'org.xfce.settings.default-applications': 'preferences-desktop-default-applications', 'org.xfce.settings.display': 'preferences-desktop-display',
 'org.xfce.settings.keyboard': 'preferences-desktop-keyboard', 'org.xfce.settings.manager': 'preferences-system',
 'org.xfce.settings.mouse': 'preferences-desktop-mouse', 'org.xfce.taskmanager': 'utilities-system-monitor',
 'org.xfce.terminal': 'utilities-terminal', 'org.xfce.terminalemulator': 'utilities-terminal', 'org.xfce.thunar': 'system-file-manager',
 'org.xfce.volman': 'drive-removable-media-usb-pendrive', 'org.xfce.webbrowser': 'internet-web-browser',
 'org.xfce.workspaces': 'preferences-desktop-virtual', 'org.xfce.xfdesktop': 'user-desktop',
 'org.xfce.xfwm4': 'preferences-desktop-theme-windowdecorations', 'org.xfce.xfwm4-tweaks': 'preferences-system-windows-actions',
 'user-info': 'preferences-desktop-user', 'xfce4-clipman-plugin': 'org.kde.plasma.clipboard', 'xfsm-logout': 'system-log-out',
}
ALL = {**PROBE, **D}
def render(fn): i = Icon(); fn(i); return i.svg()
