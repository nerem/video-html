# Project instructions

When a user asks to convert a PowerPoint file in this folder to HTML, actually perform the conversion. On Windows, use `.\pptx-to-html.cmd --file FILE.pptx --output FILE.html`, adjusting the filenames and output to the request. Before overwriting an existing output file, check whether the request authorizes it. Use a different output path if the user requests one.

The converter and its template are in `pptx-video-zu-html`. Use `--reference FILE.html` only when the specified HTML file should supply a missing title; it is not read as a complete layout template. Review and report the converter's specific warnings. If a video is linked or missing, ask for the original video file or a PowerPoint with the video embedded.

Check the result against the presentation for text, order, and video assignments, and, where possible, playback and controls. Claim only tests actually performed. Return the generated HTML file as a clickable download. When appropriate, explain that on iPhone and iPad the file should be served as a webpage and opened via its URL in Safari; the Files or ChatGPT preview can block the controls. Set up separate video hosting only if explicitly requested.
