set -e
A=scripts/poem_audio.py
NO=$1; INTRO=$2; BODY=$3; BG=$4
python3 $A fetch "$INTRO" /tmp/l${NO}_intro.wav
python3 $A fetch "$BODY" /tmp/l${NO}_body.wav
python3 $A stitch /tmp/l${NO}_intro.wav /tmp/l${NO}_body.wav /tmp/l${NO}_full.wav
python3 $A mix /tmp/l${NO}_full.wav "音频/${BG}" /tmp/l${NO}_mix.wav
python3 $A norm /tmp/l${NO}_mix.wav /tmp/l${NO}_norm.wav
ffmpeg -y -loglevel error -i /tmp/l${NO}_norm.wav -codec:a libmp3lame -b:a 96k docs/audio/lesson${NO}.mp3
cp /tmp/l${NO}_intro.wav 音频/第${NO}课-报题.wav
ffprobe -v error -show_entries format=duration -of default=nw=1 docs/audio/lesson${NO}.mp3 | tr '\n' ' '; echo "<= $NO"
