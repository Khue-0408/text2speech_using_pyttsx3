#!/usr/bin/env python3
"""
Setup script for Windows to download and install ffmpeg automatically
"""

import os
import sys
import zipfile
import urllib.request
import tempfile
from pathlib import Path

def download_ffmpeg_windows():
    """Download and extract ffmpeg for Windows"""
    print("Downloading ffmpeg for Windows...")
    
    # FFmpeg release URL for Windows (64-bit)
    url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
    
    # Create ffmpeg directory
    ffmpeg_dir = Path("C:/ffmpeg")
    ffmpeg_dir.mkdir(exist_ok=True)
    
    # Download to temp file
    with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as tmp_file:
        print("Downloading... This may take a few minutes.")
        try:
            urllib.request.urlretrieve(url, tmp_file.name)
            print(f"Downloaded to {tmp_file.name}")
            
            # Extract
            print(f"Extracting to {ffmpeg_dir}...")
            with zipfile.ZipFile(tmp_file.name, 'r') as zip_ref:
                zip_ref.extractall(ffmpeg_dir)
            
            # Find the extracted folder and move contents
            extracted_folders = [f for f in ffmpeg_dir.iterdir() if f.is_dir()]
            if extracted_folders:
                extracted_folder = extracted_folders[0]
                bin_folder = extracted_folder / "bin"
                if bin_folder.exists():
                    # Move bin contents to ffmpeg/bin
                    target_bin = ffmpeg_dir / "bin"
                    if target_bin.exists():
                        import shutil
                        shutil.rmtree(target_bin)
                    bin_folder.rename(target_bin)
                    
                    # Clean up extracted folder
                    import shutil
                    shutil.rmtree(extracted_folder)
            
            print("FFmpeg extracted successfully!")
            return True
            
        except Exception as e:
            print(f"Error downloading ffmpeg: {e}")
            return False
        finally:
            # Clean up temp file
            try:
                os.unlink(tmp_file.name)
            except:
                pass
    
    return False

def add_to_path():
    """Add ffmpeg to Windows PATH"""
    ffmpeg_bin = "C:\\ffmpeg\\bin"
    
    if not os.path.exists(ffmpeg_bin):
        print(f"Error: {ffmpeg_bin} does not exist")
        return False
    
    # Get current PATH
    current_path = os.environ.get("PATH", "")
    
    if ffmpeg_bin not in current_path:
        print("Adding ffmpeg to PATH environment variable...")
        try:
            # This will only affect the current session
            os.environ["PATH"] = ffmpeg_bin + os.pathsep + current_path
            print("FFmpeg added to PATH for this session.")
            print("To make this permanent, please add C:\\ffmpeg\\bin to your system PATH manually:")
            print("1. Press Win + R, type 'sysdm.cpl' and press Enter")
            print("2. Click 'Environment Variables'")
            print("3. Under 'System Variables', find and select 'Path', then click 'Edit'")
            print("4. Click 'New' and add: C:\\ffmpeg\\bin")
            print("5. Click OK to save")
            return True
        except Exception as e:
            print(f"Error adding to PATH: {e}")
            return False
    else:
        print("FFmpeg is already in PATH")
        return True

def test_ffmpeg():
    """Test if ffmpeg is working"""
    try:
        import subprocess
        result = subprocess.run(["ffmpeg", "-version"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✓ FFmpeg is working correctly!")
            return True
        else:
            print("✗ FFmpeg test failed")
            return False
    except FileNotFoundError:
        print("✗ FFmpeg not found in PATH")
        return False
    except Exception as e:
        print(f"✗ Error testing ffmpeg: {e}")
        return False

def main():
    print("Windows FFmpeg Setup")
    print("=" * 40)
    
    # Check if ffmpeg already exists
    if os.path.exists("C:/ffmpeg/bin/ffmpeg.exe"):
        print("FFmpeg already installed at C:/ffmpeg/bin/")
        if test_ffmpeg():
            print("Setup complete!")
            return
        else:
            add_to_path()
            if test_ffmpeg():
                print("Setup complete!")
                return
    
    # Download and install
    print("FFmpeg not found. Installing...")
    if download_ffmpeg_windows():
        if add_to_path():
            if test_ffmpeg():
                print("\n" + "=" * 40)
                print("✓ FFmpeg setup complete!")
                print("You can now run main.py with MP3 conversion support.")
            else:
                print("FFmpeg installed but not working properly.")
        else:
            print("FFmpeg installed but could not add to PATH.")
    else:
        print("Failed to install FFmpeg.")
        print("Please install manually from https://ffmpeg.org/download.html")

if __name__ == "__main__":
    main()
