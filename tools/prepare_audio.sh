#!/usr/bin/env bash
# 从 OpenGameArt CC0 公共素材重建重启版音频；外部站点不可达时降级为静音/保留原音频，
# 保证 CI 构建不被第三方网络波动中断。
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
A="$ROOT/game/audio"
W="$(mktemp -d)"
trap 'rm -rf "$W"' EXIT
mkdir -p "$A/ui"

fetch() {
    curl -fsSL --retry 2 --retry-delay 2 --connect-timeout 12 --max-time 60 -o "$2" "$1" || return 1
    test -s "$2"
}

silence_ogg() {
    ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=44100:cl=mono \
        -t "${2:-0.06}" -c:a libvorbis "$1" || return 1
}

copy_or_silence() {
    if [ -s "$1" ]; then
        cp "$1" "$2"
    else
        silence_ogg "$2"
        echo "fallback silence: $2"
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

copy_or_silence "$W/u/click_1.ogg"             "$A/ui/ui_click.ogg"
copy_or_silence "$W/k/Audio/click_003.ogg"     "$A/ui/ui_hover.ogg"
copy_or_silence "$W/k/Audio/confirmation_001.ogg" "$A/ui/ui_confirm.ogg"
copy_or_silence "$W/k/Audio/back_002.ogg"      "$A/ui/ui_cancel.ogg"
copy_or_silence "$W/k/Audio/error_004.ogg"     "$A/ui/ui_error.ogg"
copy_or_silence "$W/k/Audio/maximize_001.ogg"  "$A/ui/ui_open.ogg"
copy_or_silence "$W/k/Audio/close_001.ogg"     "$A/ui/ui_close.ogg"
copy_or_silence "$W/k/Audio/glitch_001.ogg"    "$A/ui/ui_glitch.ogg"
copy_or_silence "$W/u/Ding.ogg"                "$A/ui/ui_clue.ogg"
copy_or_silence "$W/u/alarm.ogg"               "$A/ui/ui_alert.ogg"
copy_or_silence "$W/u/ding_deep.ogg"           "$A/ui/ui_chapter.ogg"

if fetch "https://opengameart.org/sites/default/files/IswearIsawit.ogg" "$W/suspense.ogg"; then
    cp "$W/suspense.ogg" "$A/bgm_suspense.ogg"
    ffmpeg -y -loglevel error -i "$W/suspense.ogg" -acodec libmp3lame -b:a 160k "$A/suhuan1.mp3"
elif [ ! -s "$A/suhuan1.mp3" ]; then
    silence_ogg "$A/bgm_suspense.ogg" 0.5
    ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=44100:cl=mono -t 0.5 \
        -acodec libmp3lame "$A/suhuan1.mp3"
    echo "WARN: suspense BGM kept original or silence fallback"
fi

if fetch "https://opengameart.org/sites/default/files/GoshtPiano2.ogg" "$W/piano.ogg"; then
    cp "$W/piano.ogg" "$A/bgm_piano.ogg"
elif [ ! -s "$A/bgm_piano.ogg" ]; then
    silence_ogg "$A/bgm_piano.ogg" 0.5
fi

if [ -s "$W/u/chimes.ogg" ]; then
    ffmpeg -y -loglevel error -i "$W/u/chimes.ogg" -acodec libmp3lame -b:a 128k "$A/classbell.mp3"
elif [ ! -s "$A/classbell.mp3" ]; then
    ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=44100:cl=mono -t 0.5 \
        -acodec libmp3lame "$A/classbell.mp3"
fi

echo "Audio preparation finished."
