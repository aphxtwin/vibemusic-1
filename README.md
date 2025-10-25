# Vibe Music - Audio Stem Separator

A Python project for separating audio tracks into individual stems (vocals, drums, bass, and other instruments) using Demucs and processing them for further use.

## Features

- Separate audio tracks into stems using Demucs (htdemucs model)
- Normalize audio files to specific sample rates and formats
- Process multiple songs in batch
- Support for various audio formats

## Requirements

- Python 3.12+
- Linux OS (tested on Ubuntu)

## Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd vibe-music
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install demucs librosa soundfile numpy python-osc
```

**Note:** If you encounter issues installing older packages like spleeter, focus on using `demucs` which is actively maintained and works well with Python 3.12.

### Required packages:
- **demucs** - State-of-the-art source separation
- **librosa** - Audio analysis and processing
- **soundfile** - Audio file I/O
- **numpy** - Numerical computing
- **python-osc** - OSC protocol support (if needed)

## Project Structure

```
vibe-music/
├── originals/          # Place your original audio files here
├── separated/          # Output directory for separated stems
│   └── htdemucs/      # Demucs model output
│       └── <song_name>/
│           ├── bass.wav
│           ├── drums.wav
│           ├── vocals.wav
│           ├── other.wav
│           └── fixed/  # Normalized audio files
├── prepare_stems.py    # Batch stem normalization script
├── normalize_audio.py  # Audio normalization utility
└── README.md
```

## Usage

### 1. Separate audio into stems using Demucs

Place your audio files in the `originals/` directory, then run:

```bash
demucs -n htdemucs originals/your_song.mp3
```

This will create separated stems in `separated/htdemucs/your_song/`:
- `vocals.wav` - Vocal track
- `drums.wav` - Drum track
- `bass.wav` - Bass track
- `other.wav` - Other instruments (guitars, synths, etc.)

### 2. Normalize audio files

After separation, you can normalize the audio files to a specific sample rate and format:

#### Option A: Using the normalization script

```bash
python normalize_audio.py
```

This script:
- Processes all WAV files in `separated/htdemucs/tame_impala_breathe_deeper/`
- Converts to 44.1kHz sample rate
- Ensures stereo (2 channel) output
- Saves as 16-bit PCM WAV
- Outputs to `fixed/` subdirectory

#### Option B: Using the batch preparation script

Edit `prepare_stems.py` to include your song directories:

```python
songs = [
    "separated/htdemucs/spinetta_las_habladurias",
    "separated/htdemucs/tame_impala_breathe_deeper"
]
```

Then run:

```bash
python prepare_stems.py
```

This script:
- Processes multiple songs at once
- Converts to 48kHz sample rate
- Normalizes volume levels
- Creates `*_norm.wav` files

### 3. Custom normalization

You can modify the scripts to adjust:
- **Sample rate**: Change `target_sr` variable (e.g., 44100, 48000)
- **Bit depth**: Modify `subtype` in `sf.write()` (e.g., 'PCM_16', 'PCM_24')
- **Channels**: Adjust `target_channels` parameter

## Example Workflow

```bash
# Activate virtual environment
source .venv/bin/activate

# Place your song in originals/
cp ~/Music/song.mp3 originals/

# Separate stems
demucs -n htdemucs originals/song.mp3

# Normalize the separated stems
python normalize_audio.py

# Your processed stems are now in:
# separated/htdemucs/song/fixed/
```

## Demucs Models

The project uses the `htdemucs` model by default, which provides high-quality separation. Other available models:

- `htdemucs` - Default, high quality (recommended)
- `htdemucs_ft` - Fine-tuned version
- `mdx_extra` - Alternative model
- `mdx_extra_q` - Quantized version (faster, lower quality)

To use a different model:

```bash
demucs -n mdx_extra originals/your_song.mp3
```

## Troubleshooting

### Virtual environment issues
Make sure to always activate the virtual environment before running scripts:
```bash
source .venv/bin/activate
```

### Package installation errors
If you encounter errors with old packages (like spleeter), stick with modern alternatives:
- Use `demucs` instead of `spleeter`
- Ensure you're using Python 3.12+

### Audio format issues
If you encounter sample rate or channel issues, use the normalization scripts to standardize your audio files.

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project uses open-source libraries. Please check individual package licenses:
- Demucs: MIT License
- Librosa: ISC License
- Soundfile: BSD License

## Acknowledgments

- [Demucs](https://github.com/facebookresearch/demucs) by Facebook Research
- [Librosa](https://librosa.org/) for audio processing
- [SoundFile](https://github.com/bastibe/python-soundfile) for audio I/O
