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

Run the shell launcher from a terminal in the repository folder; uv is not required:

```sh
sh ./pptx-to-html.sh --file x.pptx --output x_new.html
```

Install Python 3 and FFmpeg using your system's package manager and ensure `python3` and `ffmpeg` are on PATH. If needed, supply the FFmpeg location with `--ffmpeg /path/to/ffmpeg`. The launcher also works from another directory when called by its path; input and output paths are relative to the current directory.

### Options and limitations

If `--output` is omitted, the output has the same name as the presentation with an `.html` extension. The converter overwrites an existing output file. Quote paths containing spaces.

Use `--reference template.html` to take the title from an HTML file when no slide title is recognized. The layout comes from the included template; other design elements in the reference file are not imported.

If no slide or reference title is available, no page heading is added. The filename is used only as the browser tab title.

The converter reports elements it could not include. If a video is linked or missing, provide the original video file or a PowerPoint with the video embedded. Check the result for completeness and playback, especially with complex presentations. Converter messages and generated video controls are currently in German.

## iPhone and iPad

Serve the HTML file as a webpage and open its URL in Safari. Opening it in Files or ChatGPT may show a preview that blocks the video controls. Separate video hosting is not required by the converter.

## Agent skill

The skill is in `pptx-video-zu-html` and requires uv, Python, and FFmpeg. Install it for your preferred agent as described below, running the commands from the repository folder.

### Codex

On Windows, use PowerShell:

```powershell
Copy-Item -Recurse ".\pptx-video-zu-html" "$env:USERPROFILE\.codex\skills\pptx-video-zu-html"
```

On Linux or macOS, use a terminal:

```sh
mkdir -p "$HOME/.codex/skills"
cp -R pptx-video-zu-html "$HOME/.codex/skills/"
```

Restart Codex if needed. Invoke the skill with `$pptx-video-zu-html`. In this project, a natural-language request such as “Convert x.pptx to HTML” also works; project instructions are in [AGENTS.md](AGENTS.md).

### Claude Code

To install the skill for your user on Windows, run in PowerShell:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse ".\pptx-video-zu-html" "$env:USERPROFILE\.claude\skills\pptx-video-zu-html"
```

On Linux or macOS, use a terminal:

```sh
mkdir -p "$HOME/.claude/skills"
cp -R pptx-video-zu-html "$HOME/.claude/skills/"
```

In Claude Code, invoke `/pptx-video-zu-html` or ask to convert a presentation. See the [Claude Code skills documentation](https://code.claude.com/docs/en/skills) for other installation locations.

## License and credits

This project is available under the [MIT License](LICENSE.md). See [CREDITS.md](CREDITS.md) for external tools and their licenses.
