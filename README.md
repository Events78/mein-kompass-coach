# Mein Kompass · Coachversion

Coachversion des digitalen Schülercoachings „Mein Kompass“ für die Oberstufe. Die Schülerversion liegt im Repository `mein-kompass`.

Enthalten sind alle Module der Schülerversion (Stärkencheck, Profil mit BESSI-Kompetenzbereichen und VIA-Abgleich, Stärkentraining, Fremdblick, Entwicklungsfelder, WOOP-Ziel, Interessencheck, Rückblick) und zusätzlich Coachhinweise in jedem Schritt, eine Schülerliste mit persönlichen Zugangscodes, Anlage ganzer Kurse und druckbaren Zugangskärtchen mit QR-Code, einen Generator für Freischaltcodes der sieben Arbeitsstufen, eine erweiterte Auswertung mit Antwortmustern und Einzelantworten, das Laden eines Ergebniscodes aus der Schülerversion, ein Gesprächsleitfaden nach GROW, die Auswertungslogik, die theoretische Verankerung der Bereiche und die Quellen.

## Arbeit mit IServ

Pro Stufe eine IServ-Aufgabe mit Dateiabgabe anlegen. Die Schüler sichern ihren Ergebniscode als Datei und laden sie hoch. In der Coachversion unter „Laden“ lassen sich alle Abgaben einer Aufgabe auf einmal einlesen, als einzelne Dateien oder als ZIP-Archiv.

## Quelle

Beide Versionen entstehen aus `quelle/src.html`. Im Ordner `quelle` erzeugt `python3 build.py <Zielordner>` die Dateien `index.html` (Schülerversion) und `coach.html` (Coachversion).

## Datenschutz

Die App läuft ohne Server. Geladene Ergebniscodes werden nicht gespeichert.

Hinweis: Der Bogen ist ein eigenentwickeltes Reflexionsinstrument, kein normierter oder validierter Test.

Die QR-Codes erzeugt die eingebettete Bibliothek qrcode-generator von Kazuhiko Arase (MIT-Lizenz), siehe `quelle/qrcode.min.js`.
