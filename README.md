# PowerPoint Video to HTML

Convert a PowerPoint presentation with embedded videos into a single HTML file. Text, video posters, and videos are embedded in the output. The layout places the instructions beside the video, or above it on narrow screens.

## Usage

Requirements on all platforms are Python 3 and [FFmpeg](https://ffmpeg.org/) with `libx264` and AAC encoding support. Place the PowerPoint file in the repository folder and run the appropriate command below.

### Windows

Install [uv](https://docs.astral.sh/uv/) and run in PowerShell:

```powershell
.\pptx-to-html.cmd --file x.pptx --output x_new.html
```

The Windows launcher runs uv in offline mode, so Python must already be available locally. FFmpeg is found on PATH or in an `ffmpeg-static` package under the current user's `dev` directory. Alternatively, specify its path:

```powershell
.\pptx-to-html.cmd --file x.pptx --output x_new.html --ffmpeg "C:\path\to\ffmpeg.exe"
```

### Linux and macOS

Run the converter directly from a terminal in the repository folder; uv is not required:

```sh
python3 pptx-video-zu-html/scripts/convert.py --file x.pptx --output x_new.html
```

Install FFmpeg using your system's package manager and ensure `ffmpeg` is on PATH. If needed, supply its location with `--ffmpeg /path/to/ffmpeg`.

### Options and limitations

If `--output` is omitted, the output has the same name as the presentation with an `.html` extension. The converter overwrites an existing output file. Quote paths containing spaces.

Use `--reference template.html` to take the title from an HTML file when no slide title is recognized. The layout comes from the included template; other design elements in the reference file are not imported.

The converter reports elements it could not include. If a video is linked or missing, provide the original video file or a PowerPoint with the video embedded. Check the result for completeness and playback, especially with complex presentations. Converter messages and generated video controls are currently in German.

## iPhone and iPad

Serve the HTML file as a webpage and open its URL in Safari. Opening it in Files or ChatGPT may show a preview that blocks the video controls. Separate video hosting is not required by the converter.

## Codex skill

The skill is in `pptx-video-zu-html`. To install it for your user, run from the repository folder. On Windows, use PowerShell:

```powershell
Copy-Item -Recurse ".\pptx-video-zu-html" "$env:USERPROFILE\.codex\skills\pptx-video-zu-html"
```

On Linux or macOS, use a terminal:

```sh
mkdir -p "$HOME/.codex/skills"
cp -R pptx-video-zu-html "$HOME/.codex/skills/"
```

The Codex skill invokes uv, so install uv to use the skill on any platform.

Restart Codex if needed. Invoke the skill with `$pptx-video-zu-html`. In this project, a natural-language request such as “Convert x.pptx to HTML” also works; project instructions are in [AGENTS.md](AGENTS.md).

## License and credits

This project is available under the [MIT License](LICENSE.md). See [CREDITS.md](CREDITS.md) for external tools and their licenses.
