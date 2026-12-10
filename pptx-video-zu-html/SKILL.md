---
name: pptx-video-zu-html
description: Konvertiert PowerPoint-Dateien (.pptx) mit eingebetteten Videos auf natürliche Anfrage oder per Skill-Aufruf in eine eigenständige, herunterladbare HTML-Datei.
---

# PowerPoint-Video zu HTML

Führe bei jedem Aufruf `uv run --no-project python <skill>/scripts/convert.py INPUT.pptx OUTPUT.html` aus. Falls FFmpeg nicht im PATH liegt, verwende `--ffmpeg PFAD`. Eine vom Nutzer bereitgestellte HTML-Vorlage kann über `--reference DATEI.html` als Quelle für einen fehlenden Präsentationstitel dienen; das mitgelieferte Template bestimmt das Layout. Prüfe die Konsolenausgabe und teile konkrete Warnungen und nicht übernommene Elemente mit. Bei extern verlinkten Videos fordere die Originaldatei oder eine Präsentation mit eingebettetem Video an; liefere keine unvollständige Datei als fertiges Ergebnis.

Prüfe das Ergebnis gegen die Präsentation: Text, Reihenfolge, Videozuordnung und Einbettung. Teste die Steuerung nach Möglichkeit im Browser und berichte nur tatsächlich durchgeführte Tests. Gib genau die erzeugte HTML-Datei als Download zurück. Erkläre kurz: Auf iPhone und iPad die HTML-Datei als Webseite bereitstellen und ihre URL in Safari öffnen; die Vorschau in Dateien oder ChatGPT führt die Videosteuerung möglicherweise nicht aus. Richte separates Video-Hosting nur auf ausdrücklichen Wunsch ein.
