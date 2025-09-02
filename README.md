# Text-to-Speech Windows Setup

This project converts text to speech and saves it as WAV and MP3 files on Windows.

## Quick Start

### Option 1: Automatic Setup (Recommended)
Run the setup script as Administrator:
```cmd
setup.bat
```

### Option 2: Manual Setup

1. **Install Python packages:**
   ```cmd
   pip install pyttsx3 pydub pyaudioop
   ```

2. **Install FFmpeg (for MP3 conversion):**
   - Download from: https://ffmpeg.org/download.html
   - Extract to `C:\ffmpeg\`
   - Add `C:\ffmpeg\bin` to your PATH environment variable

3. **Run the script:**
   ```cmd
   python main.py
   ```

## Usage

### Basic usage:
```cmd
python main.py
```
This will convert the default text "You are so beautiful" to speech.

### Custom text:
```cmd
python main.py "Your custom text here"
```

### Changing voice settings:
Edit the variables in `main.py`:
- `PREFERRED_VOICE_SUBSTR`: Voice name (e.g., "Zira", "David")
- `RATE`: Speech speed (50-400, default 180)
- `TEXT`: Default text to speak

## Windows-Specific Features

✅ **Automatic voice detection**: Lists all available Windows voices  
✅ **SAPI5 integration**: Uses Windows Speech API for best compatibility  
✅ **FFmpeg auto-detection**: Checks common installation paths  
✅ **Fallback support**: Works even without MP3 conversion  
✅ **Error handling**: Clear error messages and troubleshooting tips  

## Troubleshooting

### "No module named 'pyaudioop'" error:
```cmd
pip install pyaudioop
```

### FFmpeg not found:
1. Run `setup_windows.py` to download automatically
2. Or manually install:
   - Download from https://ffmpeg.org/download.html
   - Extract to `C:\ffmpeg\`
   - Add `C:\ffmpeg\bin` to PATH

### No voices available:
- Ensure Windows Speech Platform is installed
- Check Windows Settings > Time & Language > Speech

### Permission errors:
- Run Command Prompt as Administrator
- Check file permissions in the project directory

## Output Files

- **WAV file**: Always created (works without FFmpeg)
- **MP3 file**: Created only if FFmpeg is available
- Files are saved in the same directory as the script

## Windows Voices

Common Windows voices:
- **Microsoft David**: Male English voice
- **Microsoft Zira**: Female English voice
- **Microsoft Mark**: Male English voice (Windows 10+)

The script automatically lists all available voices on your system.

## Requirements

- **Windows 7+**
- **Python 3.8+** (tested with 3.13)
- **Windows Speech Platform** (usually pre-installed)
- **FFmpeg** (optional, for MP3 conversion)

## File Structure

```
text2speech/
├── main.py              # Main text-to-speech script
├── setup_windows.py     # Automatic FFmpeg installer
├── setup.bat           # One-click setup script
└── README.md           # This file
```
