import soundfile as sf
import numpy as np
from pathlib import Path
import sys

def normalize_audio(input_file, output_file, target_sr=44100, target_channels=2):
    """
    Normalize audio file to specific sample rate and channel count.

    Args:
        input_file: Path to input WAV file
        output_file: Path to output WAV file
        target_sr: Target sample rate (default 44100 Hz)
        target_channels: Target number of channels (default 2 for stereo)
    """
    print(f"Processing {input_file.name}...")

    # Read the audio file
    audio, sr = sf.read(input_file)

    # Resample if needed
    if sr != target_sr:
        import librosa
        audio = librosa.resample(audio.T, orig_sr=sr, target_sr=target_sr).T
        print(f"  Resampled from {sr} Hz to {target_sr} Hz")

    # Convert to target number of channels
    if audio.ndim == 1:
        # Mono to stereo
        if target_channels == 2:
            audio = np.stack([audio, audio], axis=1)
            print(f"  Converted from mono to stereo")
    elif audio.shape[1] == 1 and target_channels == 2:
        # Mono (as 2D array) to stereo
        audio = np.concatenate([audio, audio], axis=1)
        print(f"  Converted from mono to stereo")
    elif audio.shape[1] > target_channels:
        # Multi-channel to stereo (mix down)
        audio = audio[:, :target_channels]
        print(f"  Reduced from {audio.shape[1]} channels to {target_channels}")

    # Write the output file as 16-bit PCM
    sf.write(output_file, audio, target_sr, subtype='PCM_16')
    print(f"  Saved to {output_file.name}")

def main():
    # Set the directory
    input_dir = Path("separated/htdemucs/tame_impala_breathe_deeper")
    output_dir = input_dir / "fixed"

    # Create output directory
    output_dir.mkdir(exist_ok=True)

    # Process all WAV files
    wav_files = list(input_dir.glob("*.wav"))

    if not wav_files:
        print(f"No WAV files found in {input_dir}")
        sys.exit(1)

    print(f"Found {len(wav_files)} WAV files to process\n")

    for wav_file in wav_files:
        output_file = output_dir / f"{wav_file.stem}_44100.wav"
        try:
            normalize_audio(wav_file, output_file)
        except Exception as e:
            print(f"  ERROR: {e}")

    print(f"\nConversion complete! Fixed files are in the '{output_dir}' directory.")

if __name__ == "__main__":
    main()
