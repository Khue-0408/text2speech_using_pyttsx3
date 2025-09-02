# tts_offline.py
import pyttsx3
import sys
import os
from pathlib import Path
import tempfile
import traceback

# Try to import pydub with fallback
try:
    from pydub import AudioSegment
    from pydub.utils import which
    PYDUB_AVAILABLE = True
except ImportError as e:
    print(f"Warning: pydub not available ({e}). MP3 conversion will be disabled.")
    PYDUB_AVAILABLE = False
    AudioSegment = None
    which = None

TEXT = """Wishing you a wonderful start to the new academic year! May this Digital Integrated Circuit Design course bring you knowledge, inspiration, and success on your learning journey!

Introduction : Digital Integrated Circuit Design
by
Dr. Le Xuan Hai
Vice Dean in Charge
Faculty of Engineering and Technology
VNU – International School

Let's introduce ourselves.

Course Content:
Number Systems and Codes
Switching Algebra and Combinational Logic
Digital Design Practices
Verilog Hardware Description Language

Assessment methods
Attendance 10 percent
Attendance and In-class Exercises

Midterm Assessment 30 percent: Teamwork under the guidance of a mentor with session-based grading. The course employs the coaching method. Our class is divided into five groups.

Final exam 60 percent Written exam
The exam will primarily consist of quiz questions and practice questions. The format of the final exam will be notified in class at week 8.

Please write your dream on a small piece of paper and keep it secret from the person next to you.

Basic Operations
COMPLEMENT (INVERSE)
A prime equals 1 if 0 and 0 if 1
A double prime equals A
0 is low voltage
1 is high voltage

Basic Operations
AND
F is 1 if and only if A and B are both 1

Basic Operations
OR
F is 1 if and only if A or B or both are 1

Basic Theorems
Let's prove each one

Simplification Theorems
[Six identities listed on slide; see proof 6 below]

Proof 6.
Right hand side equals X plus Y
equals X times open parenthesis Y plus Y prime close parenthesis plus Y times open parenthesis X plus X prime close parenthesis
equals X Y plus X Y prime plus X Y plus X prime Y
equals X Y plus X Y prime plus X prime Y
equals open parenthesis X plus X prime close parenthesis Y plus X Y prime
equals Y plus X Y prime
equals Left hand side.

Truth Table
It can represent a boolean function.
For possible input combinations it shows the output value.
There are 2 to the power of n rows, where n is the number of input variables.
It ranges from 0 to 2 to the power of n minus 1.

Examples
Show the truth table for F equals X prime plus Y Z.
Show the followings by constructing truth tables
open parenthesis open parenthesis Z X Y close parenthesis ... close parenthesis
open parenthesis X Z X Y Z Y X ... close parenthesis

Example
Draw the network diagram for F equals X prime plus Y Z.

Example
Draw the network diagram for F equals X prime X prime Z plus ... [expression truncated in source]

Operator Precedence
Parenthesis
NOT
AND
OR

Inversion
The complement of the product is the sum of the complements.
The complement of the sum is the product of the complements.
open parenthesis X Y close parenthesis prime equals X prime plus Y prime.
open parenthesis X plus Y close parenthesis prime equals X prime Y prime.
Generalization to n variables as shown on slide.

Examples
Find the complements of
open bracket open parenthesis C B A close parenthesis close bracket
open bracket open parenthesis E D C A B close parenthesis close bracket
open bracket open parenthesis open parenthesis D B C A close parenthesis close parenthesis close bracket

Study Problems
1. Draw a network to realize the following by using only one AND gate and one OR gate
Y equals A B C D plus A B C E plus A B C F.

2. Draw a network to realize the following by using two OR gates and two AND gates
F equals open parenthesis V plus X plus W plus Y plus X plus V plus Z close parenthesis [as grouped on slide].

3. Prove the following equations using truth table
A plus A prime C equals open parenthesis A plus C close parenthesis ...
open parenthesis X Y W Z close parenthesis double prime equals ... [per slide]

Solution of problem 2
Left hand side equals open parenthesis V plus X plus W close parenthesis times open parenthesis V plus X plus Y close parenthesis times open parenthesis V plus Z close parenthesis
equals open bracket open parenthesis V plus X close parenthesis plus W times open parenthesis V plus X close parenthesis plus Y times open parenthesis V plus X close parenthesis plus W Y close bracket times open parenthesis V plus Z close parenthesis
equals open bracket open parenthesis V plus X close parenthesis times open parenthesis 1 plus W plus Y close parenthesis plus W Y close bracket times open parenthesis V plus Z close parenthesis
equals open parenthesis V plus X plus W Y close parenthesis times open parenthesis V plus Z close parenthesis
This can be implemented by two OR gates and two AND gates.

Minterms
Consider variables A and B.
Assume that they are somehow combined with AND operator.
There are 4 possible combinations.
Each of those terms is called a minterm, standard product.
In general, if there are n variables, there are 2 to the power of n minterms.
A prime B prime, A prime B, A B prime, A B.

Exercise
List the minterms for 3 variables.

A B C   Minterm              Designation
0 0 0   A prime B prime C prime     m0
0 0 1   A prime B prime C           m1
0 1 0   A prime B C prime           m2
0 1 1   A prime B C                 m3
1 0 0   A B prime C prime           m4
1 0 1   A B prime C                 m5
1 1 0   A B C prime                 m6
1 1 1   A B C                       m7

Maxterms
Consider variables A and B.
Assume that they are somehow combined with OR operator.
There are 4 possible combinations.
Each of those terms is called a maxterm, standard sums.
In general, if there are n variables, there are 2 to the power of n maxterms.
A plus B plus C, and so on.

Exercise
List the maxterms for 3 variables.

A B C   Maxterm                         Designation
0 0 0   A plus B plus C                 M0
0 0 1   A plus B plus C prime           M1
0 1 0   A plus B prime plus C           M2
0 1 1   A plus B prime plus C prime     M3
1 0 0   A prime plus B plus C           M4
1 0 1   A prime plus B plus C prime     M5
1 1 0   A prime plus B prime plus C     M6
1 1 1   A prime plus B prime plus C prime  M7

Example
Express F in the sum of minterms and product of maxterms formats:
Sigma m of open parenthesis 0, 1, 3 close parenthesis.
Pi M of open parenthesis 2, 4, 5, 6, 7 close parenthesis.
F equals A B prime plus C A prime B C ... [per expressions on slide]

Sum of Products
All products are the product of single variable only.
Examples marked YES or NO as on slide.

Sum of Products
One or more AND gates feeding a single OR gate at the output.
Example expression shown on slide.

Product of Sums
All sums are the sums of single variables.
Examples marked YES or NO as on slide.

Product of Sums
One or more OR gates feeding a single AND gate at the output.
Example expression shown on slide.

Logic Gates
F equals A NAND B.
F equals A NOR B.

Exclusive OR
A xor B equals A prime B plus A B prime.
Identities on slide:
A xor A equals 0.
A xor 0 equals A.
A xor 1 equals A prime.
Bracket note: the original slide shows a probable typo.

Equivalence
Equivalence is the complement of exclusive OR.
A equivalent B equals A prime B prime plus A B.
A equivalent B equals open parenthesis A plus B prime close parenthesis times open parenthesis A prime plus B close parenthesis.
Exercise: F equals open parenthesis A equivalent B close parenthesis plus open parenthesis A xor C prime close parenthesis. Simplify it.

Integrated Circuits
S S I, Small Scale — Less than 10 gates in a package.
M S I, Medium Scale — 10 to 1000 gates in a package.
L S I, Large Scale — thousands of gates in a single package.
V L S I, Very Large Scale — hundreds of thousands of gates in a single package.

The Karnaugh map, also known as the K map, is a method to simplify boolean algebra expressions.
The Karnaugh map reduces the need for extensive calculations by taking advantage of humans' pattern recognition capability.
The required boolean results are transferred from a truth table onto a two dimensional grid where the cells are ordered in Gray code, and each cell position represents one combination of input conditions, while each cell value represents the corresponding output value. Optimal groups of ones or zeros are identified.
These terms can be used to write a minimal boolean expression representing the required logic."""
           # nội dung
WAV_PATH = Path("you_are_so_beautiful.wav")   # file trung gian
MP3_PATH = Path("you_are_so_beautiful.mp3")   # file đầu ra

# Tùy chọn: thay chuỗi này để chọn voice theo tên (VD: 'Zira' trên Windows, 'Samantha' trên macOS)
PREFERRED_VOICE_SUBSTR = "David"   # để rỗng nếu không quan trọng

# Tùy chọn: tốc độ nói (mặc định khoảng 200). 150 chậm, 220 nhanh.
RATE = 170

def pick_voice(engine, prefer_substr=""):
    try:
        voices = engine.getProperty("voices")
        if not voices:
            print("Warning: No voices found")
            return None
            
        # In danh sách voice để bạn tham khảo
        print("Available voices:")
        for v in voices:
            # id, name, languages có thể khác nhau theo OS
            name = getattr(v, 'name', 'Unknown')
            print(f"- id={v.id} | name={name}")

        if prefer_substr:
            for v in voices:
                voice_name = getattr(v, "name", "")
                if prefer_substr.lower() in voice_name.lower():
                    print(f"Selected voice: {voice_name}")
                    return v.id
        
        # fallback: dùng voice đầu tiên
        if voices:
            selected_voice = getattr(voices[0], 'name', 'Unknown')
            print(f"Using fallback voice: {selected_voice}")
            return voices[0].id
        return None
    except Exception as e:
        print(f"Error in pick_voice: {e}")
        return None

def text_to_wav(text, wav_path, rate, prefer_substr):
    try:
        print("Initializing TTS engine...")
        engine = pyttsx3.init(driverName='sapi5')  # Explicitly use SAPI5 on Windows
        
        # Set rate with bounds checking
        min_rate = 50
        max_rate = 400
        rate = max(min_rate, min(max_rate, rate))
        engine.setProperty("rate", rate)
        print(f"Speech rate set to: {rate}")

        voice_id = pick_voice(engine, prefer_substr)
        if voice_id:
            engine.setProperty("voice", voice_id)
        else:
            print("Warning: Could not set preferred voice, using default")

        # Ensure output directory exists
        wav_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"Saving speech to: {wav_path}")
        engine.save_to_file(text, str(wav_path))
        engine.runAndWait()
        
        # Verify the file was created
        if wav_path.exists():
            print(f"WAV file created successfully: {wav_path}")
            return True
        else:
            print("Error: WAV file was not created")
            return False
            
    except Exception as e:
        print(f"Error in text_to_wav: {e}")
        traceback.print_exc()
        return False

def check_ffmpeg():
    """Check if ffmpeg is available"""
    try:
        import subprocess
        result = subprocess.run(["ffmpeg", "-version"], 
                              capture_output=True, text=True, timeout=5)
        return result.returncode == 0
    except:
        pass
    
    # Try common Windows ffmpeg locations
    common_paths = [
        "C:\\ffmpeg\\bin\\ffmpeg.exe",
        "C:\\Program Files\\ffmpeg\\bin\\ffmpeg.exe",
        "C:\\Program Files (x86)\\ffmpeg\\bin\\ffmpeg.exe"
    ]
    
    for path in common_paths:
        if os.path.exists(path):
            # Add to PATH temporarily
            ffmpeg_dir = os.path.dirname(path)
            if ffmpeg_dir not in os.environ.get("PATH", ""):
                os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ.get("PATH", "")
            # Test again
            try:
                import subprocess
                result = subprocess.run([path, "-version"], 
                                      capture_output=True, text=True, timeout=5)
                return result.returncode == 0
            except:
                continue
    
    return False

def wav_to_mp3_fallback(wav_path, mp3_path):
    """Fallback MP3 conversion using subprocess and ffmpeg directly"""
    try:
        import subprocess
        
        # Try to find ffmpeg
        ffmpeg_cmd = "ffmpeg"
        if not check_ffmpeg():
            # Try common Windows locations
            possible_paths = [
                "C:\\ffmpeg\\bin\\ffmpeg.exe",
                "C:\\Program Files\\ffmpeg\\bin\\ffmpeg.exe",
                "C:\\Program Files (x86)\\ffmpeg\\bin\\ffmpeg.exe"
            ]
            
            ffmpeg_found = False
            for path in possible_paths:
                if os.path.exists(path):
                    ffmpeg_cmd = path
                    ffmpeg_found = True
                    break
            
            if not ffmpeg_found:
                return False
        
        # Run ffmpeg command
        cmd = [
            ffmpeg_cmd,
            "-i", str(wav_path),
            "-acodec", "mp3",
            "-ab", "192k",
            "-y",  # Overwrite output file
            str(mp3_path)
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0 and mp3_path.exists():
            print(f"MP3 file created successfully using ffmpeg: {mp3_path}")
            return True
        else:
            print(f"ffmpeg error: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"Error in fallback MP3 conversion: {e}")
        return False

def wav_to_mp3(wav_path, mp3_path):
    try:
        if not wav_path.exists():
            print(f"Error: WAV file does not exist: {wav_path}")
            return False
        
        # Ensure output directory exists
        mp3_path.parent.mkdir(parents=True, exist_ok=True)
        
        if PYDUB_AVAILABLE:
            print(f"Converting {wav_path} to {mp3_path} using pydub...")
            
            if not check_ffmpeg():
                print("Warning: ffmpeg not found for pydub. Trying direct ffmpeg...")
                return wav_to_mp3_fallback(wav_path, mp3_path)
            
            # pydub uses ffmpeg underneath
            audio = AudioSegment.from_wav(str(wav_path))
            audio.export(str(mp3_path), format="mp3", bitrate="192k")
            
            if mp3_path.exists():
                print(f"MP3 file created successfully: {mp3_path}")
                return True
            else:
                print("Error: MP3 file was not created")
                return False
        else:
            print("Using fallback ffmpeg conversion...")
            return wav_to_mp3_fallback(wav_path, mp3_path)
            
    except Exception as e:
        print(f"Error in wav_to_mp3: {e}")
        print("Trying fallback conversion method...")
        return wav_to_mp3_fallback(wav_path, mp3_path)

def main():
    try:
        text = TEXT
        # Cho phép truyền nội dung qua CLI: python tts_offline.py "Hello world"
        if len(sys.argv) > 1:
            text = " ".join(sys.argv[1:])

        print(f"Text to synthesize: '{text}'")
        print("=" * 50)
        
        # Check system compatibility
        if not PYDUB_AVAILABLE:
            print("Note: pydub not available. Only WAV output will be generated.")

        print("Step 1: Synthesizing text to WAV...")
        success = text_to_wav(text, WAV_PATH, RATE, PREFERRED_VOICE_SUBSTR)
        
        if not success:
            print("Failed to create WAV file. Exiting.")
            return 1

        if PYDUB_AVAILABLE or check_ffmpeg():
            print("\nStep 2: Converting WAV to MP3...")
            success = wav_to_mp3(WAV_PATH, MP3_PATH)
            
            if success:
                print("\n" + "=" * 50)
                print(f"Success! MP3 saved to: {MP3_PATH.resolve()}")
                
                # Clean up WAV file if MP3 creation was successful
                try:
                    if WAV_PATH.exists():
                        WAV_PATH.unlink()
                        print("Temporary WAV file cleaned up.")
                except:
                    print("Could not clean up temporary WAV file.")
            else:
                print("Failed to create MP3 file.")
                print(f"WAV file is available at: {WAV_PATH.resolve()}")
        else:
            print("\nStep 2: MP3 conversion skipped (ffmpeg not available)")
            print("=" * 50)
            print(f"Success! WAV file saved to: {WAV_PATH.resolve()}")
            print("\nTo enable MP3 conversion:")
            print("1. Download ffmpeg from https://ffmpeg.org/download.html")
            print("2. Extract to C:\\ffmpeg\\")
            print("3. Add C:\\ffmpeg\\bin to your PATH environment variable")
            print("4. Or run: python setup_windows.py")
            
        return 0
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}")
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
