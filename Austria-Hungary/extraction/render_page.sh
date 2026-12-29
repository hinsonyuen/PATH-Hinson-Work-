#!/bin/bash
# Runs ON HINSON'S PC. Render one PDF page to PNG for reading.
# Usage: bash $HOME/mnt/Documents/AHExtraction/render_page.sh <YEAR> <pdf> <page> [dpi] [extra pdftoppm args, e.g. -x 0 -y 0 -W 1200 -H 900]
# Writes AHExtraction/pages/<YEAR>/p<page>[_tag].png and prints its Windows path for device_stage_files.
Y=$1; PDF=$2; P=$3; R=${4:-130}; shift 4 2>/dev/null
W=$HOME/mnt/Documents/AHExtraction; mkdir -p $W/pages/$Y
TAG=""; [ $# -gt 0 ] && TAG="_$(echo "$*" | tr -dc '0-9' | head -c 12)"
OUT=$W/pages/$Y/p${P}_r${R}${TAG}
pdftoppm -f $P -l $P -r $R -gray -png -singlefile "$@" "$PDF" $OUT
echo "C:\\Users\\user\\Documents\\AHExtraction\\pages\\$Y\\$(basename $OUT).png"
