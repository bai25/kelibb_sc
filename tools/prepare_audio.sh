#!/usr/bin/env bash
# 从 OpenGameArt CC0 公共素材重建重启版音频（前置：game/audio 为分支原始素材）
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
A="$ROOT/game/audio"
W="$(mktemp -d)"
trap 'rm -rf "$W"' EXIT
mkdir -p "$A/ui"

curl -fsSL --max-time 120 -o "$W/ui_ogg.zip"        "https://opengameart.org/sites/default/files/ui_ogg.zip"
curl -fsSL --max-time 120 -o "$W/kenney.zip"        "https://opengameart.org/sites/default/files/kenney_interfaceSounds.zip"
curl -fsSL --max-time 120 -o "$W/suspense.ogg"      "https://opengameart.org/sites/default/files/IswearIsawit.ogg"
curl -fsSL --max-time 120 -o "$W/piano.ogg"         "https://opengameart.org/sites/default/files/GoshtPiano2.ogg"
unzip -oq "$W/ui_ogg.zip" -d "$W/u"
unzip -oq "$W/kenney.zip" -d "$W/k"

cp "$W/u/click_1.ogg"           "$A/ui/ui_click.ogg"
cp "$W/k/Audio/click_003.ogg"   "$A/ui/ui_hover.ogg"
cp "$W/k/Audio/confirmation_001.ogg" "$A/ui/ui_confirm.ogg"
cp "$W/k/Audio/back_002.ogg"    "$A/ui/ui_cancel.ogg"
cp "$W/k/Audio/error_004.ogg"   "$A/ui/ui_error.ogg"
cp "$W/k/Audio/maximize_001.ogg" "$A/ui/ui_open.ogg"
cp "$W/k/Audio/close_001.ogg"   "$A/ui/ui_close.ogg"
cp "$W/k/Audio/glitch_001.ogg"  "$A/ui/ui_glitch.ogg"
cp "$W/u/Ding.ogg"              "$A/ui/ui_clue.ogg"
cp "$W/u/alarm.ogg"             "$A/ui/ui_alert.ogg"
cp "$W/u/ding_deep.ogg"         "$A/ui/ui_chapter.ogg"
cp "$W/suspense.ogg"            "$A/bgm_suspense.ogg"
cp "$W/piano.ogg"               "$A/bgm_piano.ogg"

# 同名替换，剧情脚本零改动
ffmpeg -y -loglevel error -i "$W/suspense.ogg" -acodec libmp3lame -b:a 160k "$A/suhuan1.mp3"
ffmpeg -y -loglevel error -i "$W/u/chimes.ogg" -acodec libmp3lame -b:a 128k "$A/classbell.mp3"
echo "CC0 audio prepared."
