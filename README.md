# PowerPoint mit Video zu HTML

Dieses Werkzeug wandelt eine PowerPoint-Datei mit eingebetteten Videos in eine einzelne HTML-Datei um. Text, Videovorschaubilder und Videos werden in die Datei eingebettet. Das Layout zeigt den Arbeitsauftrag neben dem Video, auf schmalen Bildschirmen darüber.

## Verwendung

PowerPoint-Datei in diesen Ordner legen und hier in PowerShell ausführen:

```powershell
.\pptx-to-html.cmd --file x.pptx --output x_neu.html
```

Ohne `--output` heißt die Ausgabedatei wie die PowerPoint-Datei, mit der Endung `.html`. Der Konverter überschreibt eine vorhandene Ausgabedatei. Dateinamen mit Leerzeichen in Anführungszeichen setzen.

Voraussetzungen sind `uv`, ein lokal installiertes Python und FFmpeg. Das Skript findet FFmpeg im PATH oder, auf diesem Rechner, in einem `ffmpeg-static`-Paket unter `C:\Users\Felix\dev`. Andernfalls den Pfad angeben:

```powershell
.\pptx-to-html.cmd --file x.pptx --output x_neu.html --ffmpeg "C:\Pfad\zu\ffmpeg.exe"
```

Mit `--reference vorlage.html` kann der Titel einer HTML-Datei verwendet werden, wenn die PowerPoint keinen erkannten Folientitel enthält. Das Layout stammt aus der mitgelieferten Vorlage; andere Gestaltungselemente der angegebenen HTML-Datei werden nicht übernommen.

Der Konverter gibt Warnungen über nicht übernommene Elemente aus. Bei verlinkten oder fehlenden Videos benötigt er eine PowerPoint mit eingebettetem Video beziehungsweise die Originalvideodatei. Das Ergebnis sollte auf Vollständigkeit und Wiedergabe geprüft werden, besonders bei komplexen Präsentationen.

## Auf iPhone und iPad

Die HTML-Datei als Webseite bereitstellen und ihre URL in Safari öffnen. Beim Antippen in „Dateien“ oder ChatGPT kann eine Dateivorschau erscheinen, in der die Videosteuerung nicht läuft. Eine separate Bereitstellung des Videos ist dafür nicht eingerichtet.

## Codex-Skill

Der Skill liegt im Ordner `pptx-video-zu-html`. Für die persönliche Installation einmalig in PowerShell ausführen:

```powershell
Copy-Item -Recurse "C:\Users\Felix\dev\video-html\pptx-video-zu-html" "$env:USERPROFILE\.codex\skills\pptx-video-zu-html"
```

Danach Codex gegebenenfalls neu starten. Der Skill kann mit `$pptx-video-zu-html` aufgerufen werden. In diesem Projekt ist auch eine natürliche Anweisung wie „Mach aus x.pptx eine HTML-Datei“ möglich; die Projektanweisungen stehen in `AGENTS.md`.
