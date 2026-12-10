#!/bin/sh

SCRIPT_DIR=$(CDPATH= cd -P "$(dirname "$0")" && pwd) || exit 1
exec python3 "$SCRIPT_DIR/pptx-video-zu-html/scripts/convert.py" "$@"
