#!/bin/bash
# usage: chk.sh F  -> render Screens page + diff vs base (shows only changed screens)
cd /home/claude/w/handoff && source ../env.sh && $BIN render $1 --page "PyLearn Screens" -o v2/page.png --scale 1 >/dev/null 2>&1; python3 diff.py > /tmp/p_diff.txt; paste <(awk '{print $1,$4}' /tmp/base_diff.txt) <(awk '{print $4}' /tmp/p_diff.txt) | awk '{split($2,a,"=");split($3,b,"=");if (a[2]!=b[2]) print $1,a[2],"->",b[2]}'; echo checked
