# PowerPoint Video to HTML

Convert a PowerPoint presentation with embedded videos into a single HTML file. Text, video posters, and videos are embedded in the output. The layout places the instructions beside the video, or above it on narrow screens.

## Usage

Place the PowerPoint file in this folder and run in PowerShell:

```powershell
.\pptx-to-html.cmd --file x.pptx --output x_new.html
```

If `--output` is omitted, the output has the same name as the presentation with an `.html` extension. The converter overwrites an existing output file. Quote paths containing spaces.

Requirements are [uv](https://docs.astral.sh/uv/), a locally installed Python, and [FFmpeg](https://ffmpeg.org/) with `libx264` and AAC encoding support. The Windows launcher runs uv in offline mode, so Python must already be available locally. FFmpeg is found on PATH or in an `ffmpeg-static` package under the current user's `dev` directory. Alternatively, specify its path:

```powershell
.\pptx-to-html.cmd --file x.pptx --output x_new.html --ffmpeg "C:\path\to\ffmpeg.exe"
```

Use `--reference template.html` to take the title from an HTML file when no slide title is recognized. The layout comes from the included template; other design elements in the reference file are not imported.

The converter reports elements it could not include. If a video is linked or missing, provide the original video file or a PowerPoint with the video embedded. Check the result for completeness and playback, especially with complex presentations. Converter messages and generated video controls are currently in German.

## iPhone and iPad

Serve the HTML file as a webpage and open its URL in Safari. Opening it in Files or ChatGPT may show a preview that blocks the video controls. Separate video hosting is not required by the converter.

## Codex skill

The skill is in `pptx-video-zu-html`. To install it for your user, run from the repository folder:

```powershell
Copy-Item -Recurse ".\pptx-video-zu-html" "$env:USERPROFILE\.codex\skills\pptx-video-zu-html"
```

Restart Codex if needed. Invoke the skill with `$pptx-video-zu-html`. In this project, a natural-language request such as “Convert x.pptx to HTML” also works; project instructions are in [AGENTS.md](AGENTS.md).

## License and credits

This project is available under the [MIT License](LICENSE.md). See [CREDITS.md](CREDITS.md) for external tools and their licenses.
