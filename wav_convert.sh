mkdir -p fixed
for f in *.wav; do
  ffmpeg -i "$f" -ar 44100 -ac 2 -sample_fmt s16 "fixed/${f%.*}_44100.wav"
done
echo "Conversion complete. Fixed files are in the 'fixed' directory."