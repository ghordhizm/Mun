#!/bin/bash
# Yemek renk presetleri (ffmpeg -vf zinciri basar). Kullanım: grade.sh et|yesil|tatli|beyaz|kasap
# ffmpeg -i in.mp4 -vf "$(grade.sh et)" ...   — önce tek karede dene, abartma (marka renkleri bozulmasın).
case "$1" in
  et)     echo "curves=m='0/0.02 0.25/0.22 0.75/0.78 1/0.98',colorbalance=rm=0.02:bm=-0.02:pl=1,vibrance=intensity=0.08,unsharp=5:5:0.5:5:5:0.0" ;;  # nötr ışıklı çekim; vitrin zaten kırmızıysa 'kasap'
  yesil)  echo "eq=contrast=1.06:brightness=0.02:saturation=1.08,selectivecolor=correction_method=relative:greens='0.08 0 -0.14 0':yellows='0 0 -0.08 0',unsharp=5:5:0.45:5:5:0.0" ;;
  tatli)  echo "curves=m='0/0.01 0.30/0.28 0.75/0.80 1/1',colorbalance=rm=0.05:gm=0.02:bm=-0.05:pl=1,eq=saturation=1.12:gamma=1.02,unsharp=5:5:0.4:5:5:0.0" ;;
  beyaz)  echo "eq=contrast=1.05:brightness=0.02:saturation=1.08,colorbalance=bh=0.02:pl=1,unsharp=5:5:0.4:5:5:0.0" ;;
  kasap)  echo "colortemperature=temperature=7200:mix=0.5,curves=m='0/0.02 0.25/0.22 0.75/0.78 1/0.98',hue=s=0.92,unsharp=5:5:0.45:5:5:0.0" ;;  # kırmızı vitrin ışığını nötrler
  *) echo "preset: et yesil tatli beyaz kasap" >&2; exit 1 ;;
esac
