cd /home/claude/re; (for f in work_22/v_*.mp4; do case $f in *part*) ;; *) echo "file '$(basename $f)'";; esac; done) > work_22/list.txt
ffmpeg -y -v error -f concat -safe 0 -i work_22/list.txt -i work_22/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest $1
