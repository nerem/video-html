@echo off
setlocal
if not defined UV_CACHE_DIR set "UV_CACHE_DIR=%~dp0.uv-cache"
uv run --offline --no-project python "%~dp0pptx-video-zu-html\scripts\convert.py" %*
exit /b %errorlevel%
