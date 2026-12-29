#!/usr/bin/env bash
# 从 OpenGameArt CC0 公共素材重建重启版音频；外部站点或 ffmpeg 不可用时优雅降级，
# 不中断 CI 构建（缺失的 UI 音效可选，Ren'Py 静音跳过）。
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
A="$ROOT/game/audio"
W="$(mktemp -d)"
trap 'rm -rf "$W"' EXIT
mkdir -p "$A/ui"

fetch() {
    curl -fsSL --retry 2 --retry-delay 2 --connect-timeout 10 --max-time 45 -o "$2" "$1" || return 1
    test -s "$2"
}

copy_if_ready() {
    if [ -s "$1" ]; then
        cp "$1" "$2"
    else
        echo "optional UI sound skipped: $2"
    fi
}

if fetch "https://opengameart.org/sites/default/files/ui_ogg.zip" "$W/ui_ogg.zip" \
    && unzip -oq "$W/ui_ogg.zip" -d "$W/u"; then
    echo "Robin Lamb UI Sound Effects ready"
else
    echo "WARN: ui_ogg.zip unavailable"
fi

if fetch "https://opengameart.org/sites/default/files/kenney_interfaceSounds.zip" "$W/kenney.zip" \
    && unzip -oq "$W/kenney.zip" -d "$W/k"; then
    echo "Kenney Interface Sounds ready"
else
    echo "WARN: kenney_interfaceSounds.zip unavailable"
fi

copy_if_ready "$W/u/click_1.ogg"             "$A/ui/ui_click.ogg"
copy_if_ready "$W/k/Audio/click_003.ogg"     "$A/ui/ui_hover.ogg"
copy_if_ready "$W/k/Audio/confirmation_001.ogg" "$A/ui/ui_confirm.ogg"
copy_if_ready "$W/k/Audio/back_002.ogg"      "$A/ui/ui_cancel.ogg"
copy_if_ready "$W/k/Audio/error_004.ogg"     "$A/ui/ui_error.ogg"
copy_if_ready "$W/k/Audio/maximize_001.ogg"  "$A/ui/ui_open.ogg"
copy_if_ready "$W/k/Audio/close_001.ogg"     "$A/ui/ui_close.ogg"
copy_if_ready "$W/k/Audio/glitch_001.ogg"    "$A/ui/ui_glitch.ogg"
copy_if_ready "$W/u/Ding.ogg"                "$A/ui/ui_clue.ogg"
copy_if_ready "$W/u/alarm.ogg"               "$A/ui/ui_alert.ogg"
copy_if_ready "$W/u/ding_deep.ogg"           "$A/ui/ui_chapter.ogg"

# 背景音乐与铃声：下载成功且具备 ffmpeg 时覆盖原音频，否则保留原仓库自带版本
HAS_FFMPEG=0
command -v ffmpeg >/dev/null 2>&1 && HAS_FFMPEG=1

if fetch "https://opengameart.org/sites/default/files/IswearIsawit.ogg" "$W/suspense.ogg"; then
    cp "$W/suspense.ogg" "$A/bgm_suspense.ogg"
    if [ "$HAS_FFMPEG" = "1" ]; then
        ffmpeg -y -loglevel error -i "$W/suspense.ogg" -acodec libmp3lame -b:a 160k "$A/suhuan1.mp3"
    fi
elif [ ! -s "$A/bgm_suspense.ogg" ]; then
    cp "$A/suhuan1.mp3" "$A/bgm_suspense.ogg"
fi

if fetch "https://opengameart.org/sites/default/files/GoshtPiano2.ogg" "$W/piano.ogg"; then
    cp "$W/piano.ogg" "$A/bgm_piano.ogg"
elif [ ! -s "$A/bgm_piano.ogg" ]; then
    cp "$A/suhuan1.mp3" "$A/bgm_piano.ogg"
fi

if [ -s "$W/u/chimes.ogg" ] && [ "$HAS_FFMPEG" = "1" ]; then
    ffmpeg -y -loglevel error -i "$W/u/chimes.ogg" -acodec libmp3lame -b:a 128k "$A/classbell.mp3"
fi

echo "Audio preparation finished."
