#!/bin/bash
# BGM（魔王魂）と効果音（効果音ラボ）を取り直す。使い方: fetch_audio.sh <作業フォルダ>
# 素材そのものは再配布になるため、このリポジトリには入れない。
set -u
W="${1:?作業フォルダを指定}"; mkdir -p "$W/bgm" "$W/se"
for s in cyber29 cyber45 cyber19 cyber34 orchestra21 orchestra26 piano24 piano31 piano22 fantasy05 fantasy06 fantasy07 fantasy12 fantasy13 acoustic30 cyber08 cyber15 cyber30 acoustic11 acoustic15; do
  n=bgm_$s; [ -s "$W/bgm/$n.mp3" ] || curl -sL --max-time 60 -e "https://maou.audio/$n/" -o "$W/bgm/$n.mp3" "https://maou.audio/dl/$n/maou_$n.mp3"
done
while read -r p o; do
  [ -s "$W/se/$o.mp3" ] || curl -s --max-time 30 -e "https://soundeffect-lab.info/sound/${p%%/*}/" -o "$W/se/$o.mp3" "https://soundeffect-lab.info/sound/${p%%/*}/mp3/${p#*/}.mp3"
done <<'L'
anime/drum-roll1 drumroll
anime/roll-finish1 rollfin
anime/jajean1 jajean
anime/doon1 doon
anime/sceneswitch1 scene
anime/text-impact1 impact
anime/horror-text1 horror
anime/pico-pico-hammer1 pico
anime/typewriter-1 type
button/decision1 dec
button/cursor1 cur
anime/shock1 shock
anime/stupid3 stupid
anime/tsukkomi-1 tsukkomi
anime/question1 question
anime/correct1 correct
anime/incorrect1 incorrect
anime/kira1 kira
anime/despair1 despair
anime/recollection1 recollect
anime/approaching-fear1 fearapp
anime/slide1 slide
anime/item-get1 itemget
anime/cute-sad1 cutesad
anime/spotlight1 spotlight
anime/amount-display1 amount
anime/teardrop1 tear
environment/sea-storm1 seastorm
battle/jump1 jump
battle/highspeed-movement1 zoom
battle/punch-middle2 bonk
battle/landing1 landing
battle/power-up1 powerup
battle/dragon-fire1 fire
battle/bomb1 bomb
battle/zombie-voice1 zombie1
battle/zombie-voice2 zombie2
battle/zombie-death-throes1 zombiedie
battle/handgun-ready1 gunready
battle/shot1 shot
battle/handgun-out-bullets1 gunempty
battle/encount1 encount
anime/levelup1 levelup
anime/fall-down1 falldown
anime/clock-tower-bell1 tower
battle/magic-circle1 mcircle
anime/suck1 paku
anime/flash2 flash
anime/hyun1 hyun
anime/nyu1 nyu
battle/fighting-scene1 fight
battle/slow-motion1 slowmo
battle/slow-motion-end1 slowend
machine/snow-noise1 snow
anime/shakin1 shakin
L
file "$W"/bgm/*.mp3 "$W"/se/*.mp3 | grep -vE 'Audio|MPEG ADTS' && echo "上のファイルは音声ではない（取得失敗）" || echo "音素材OK"
