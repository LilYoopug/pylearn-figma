source /home/claude/w/env.sh; $BIN render $1 --page "PyLearn Screens" -o /tmp/p.png --scale 1 >/dev/null 2>&1; python3 /home/claude/w/px.py /tmp/base.png /tmp/p.png
