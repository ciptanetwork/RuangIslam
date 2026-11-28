#!/usr/bin/env bash
# Unduh font (lisensi OFL) ke folder ini. Tidak disimpan di repo.
set -e; cd "$(dirname "$0")"; B=https://raw.githubusercontent.com/google/fonts/main/ofl
[ -f Amiri-Regular.ttf ]    || curl -fsSL -o Amiri-Regular.ttf    $B/amiri/Amiri-Regular.ttf
[ -f Amiri-Bold.ttf ]       || curl -fsSL -o Amiri-Bold.ttf       $B/amiri/Amiri-Bold.ttf
[ -f Poppins-SemiBold.ttf ] || curl -fsSL -o Poppins-SemiBold.ttf $B/poppins/Poppins-SemiBold.ttf
[ -f Poppins-Regular.ttf ]  || curl -fsSL -o Poppins-Regular.ttf  $B/poppins/Poppins-Regular.ttf
ls -la *.ttf
