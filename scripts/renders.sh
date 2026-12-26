#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "geheel 235,42 -.05 1100x1500" "toren 230,42 -.05 1100x1500" "kroon 235,42 -.05 1300x1200" "draak 215,45 -.05 1400x1100" "hondenkop 220,45 -.05 1300x1100" "onderaan 225,42 -.05 1300x1200" "sokkel 225,42 -.05 1500x1100" "kikker 200,45 -.05 1400x1100" "rotonde 225,42 -.05 1600x1050" "lucht 215,45 -.1 1400x1200" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
