# Retrosymbole

Symbolthema für KDE Plasma und GTK im Stil von KDE Classic (KDE 2/3, um 2005). Auch die sonst
einfarbigen Werkzeug- und Statussymbole sind farbig gezeichnet.

*Icon theme for KDE Plasma and GTK in the style of KDE Classic. Monochrome toolbar and status icons are drawn in colour, too.*

![Programmsymbole](uebersicht-startmenue.png)
![Werkzeug- und Statussymbole](uebersicht-werkzeuge.png)
![GTK-4-Fenster mit farbigen Symbolen](vorschau-gtk4.png)

## Installieren

1. [Retrosymbole.tar.gz herunterladen](https://github.com/comax424/retrosymbole/raw/main/Retrosymbole.tar.gz)
2. Systemeinstellungen → Symbole → „Aus Datei installieren …“ und die Datei auswählen
3. „Retrosymbole“ auswählen und anwenden, danach offene Programme neu starten

Getestet mit Plasma 6.8.4, GTK 3.24 und GTK 4.24.

## Bekannte Lücken

- Seltene Zeichenwerkzeuge (etwa für Inkscape) und asiatische Eingabemethoden kommen aus Breeze.
- Programme, die ihr Symbol über einen festen Dateipfad laden, kann kein Symbolthema ändern.

## Selbst bauen

`python3 bau.py` erzeugt den Ordner `Retrosymbole` und das Archiv. Nötig sind `rsvg-convert` sowie die Themen
KDE Modern Classic (`KDE-Modern-Classic`) und KDE Classic (`kde-classic-icons`) in `~/.local/share/icons`.
Den vorhandenen Ordner `Retrosymbole` vorher umbenennen.

## Lizenz und Urheber

GNU LGPL, Version 3 oder später ([COPYING.LESSER](COPYING.LESSER), [COPYING](COPYING)). Das Thema baut auf **KDE Modern Classic**
(LGPL-3.0-or-later) auf und enthält Originale der **KDE-Classic**-Symbole
([frei nutzbar](LICENSE-KDE-Classic.txt)). Alle Nachweise, Änderungen und Markenhinweise: [NACHWEISE.txt](NACHWEISE.txt).

Die neuen Symbole wurden mit Claude (Anthropic) gezeichnet. Programmnamen und Logos gehören ihren Inhabern.
