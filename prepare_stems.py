import soundfile as sf, numpy as np, librosa, os

songs = [
    "separated/htdemucs/spinetta_las_habladurias",
    "separated/htdemucs/tame_impala_breathe_deeper"
]

target_sr = 48000

for s in songs:
    for stem in ["drums","bass","vocals","other"]:
        path = f"{s}/{stem}.wav"
        audio, sr = librosa.load(path, sr=target_sr)
        # normalize volume
        audio = audio / np.max(np.abs(audio))
        out = f"{s}/{stem}_norm.wav"
        sf.write(out, audio, target_sr)
        print("processed", out)
