import re
import os
from pathlib import Path

def extract_video_id(url):
    """Extract video ID from various YouTube URL formats"""
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&\n?#]+)',
        r'youtube\.com\/embed\/([^&\n?#]+)',
        r'youtube\.com\/v\/([^&\n?#]+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

def transcribe_youtube_video(video_url, output_file='transcript.txt', model_size='base'):
    """
    Download YouTube video audio and transcribe it using Whisper
    
    Args:
        video_url: YouTube video URL
        output_file: Name of output text file
        model_size: Whisper model size (tiny, base, small, medium, large)
    """
    try:
        import whisper
        import yt_dlp
        
        video_id = extract_video_id(video_url)
        if not video_id:
            video_id = video_url
        
        print(f"Processing video ID: {video_id}")
        
        # Download audio without conversion (avoid ffmpeg encoder issues)
        print("Downloading audio from YouTube...")
        
        ydl_opts = {
            'format': 'bestaudio[ext=m4a]/bestaudio',
            'outtmpl': f'{video_id}.%(ext)s',
            'quiet': False,
            'no_warnings': False,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            
        # Find the downloaded file - check for all possible extensions
        possible_files = [
            f"{video_id}.m4a", 
            f"{video_id}.webm", 
            f"{video_id}.opus",
            f"{video_id}.mp4",
            video_id  # Without extension
        ]
        audio_file = None
        for f in possible_files:
            if os.path.exists(f):
                audio_file = f
                break
        
        if not audio_file:
            # List files in directory to debug
            files = os.listdir('.')
            matching = [f for f in files if video_id in f]
            if matching:
                audio_file = matching[0]
            else:
                raise Exception(f"Could not find downloaded audio file. Files in directory: {matching}")
        
        print(f"✓ Audio downloaded: {audio_file}")
        
        # Load Whisper model
        print(f"Loading Whisper model ({model_size})...")
        print("(First time will download the model - may take a few minutes)")
        model = whisper.load_model(model_size)
        
        # Transcribe
        print("Transcribing audio (this may take a few minutes)...")
        result = model.transcribe(audio_file, fp16=False)
        
        # Save transcript
        if not output_file.endswith('.txt'):
            output_file += '.txt'
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(result['text'])
        
        # Clean up audio file
        if os.path.exists(audio_file):
            os.remove(audio_file)
            print(f"✓ Cleaned up temporary audio file")
        
        print(f"\n✓ Transcript saved to '{output_file}'")
        print(f"Total characters: {len(result['text'])}")
        print(f"Language detected: {result.get('language', 'unknown')}")
        
    except ImportError as e:
        print("\n❌ Missing required library!")
        print("\nPlease install the required packages:")
        print("  pip install openai-whisper yt-dlp")
        if 'whisper' in str(e):
            print("\nFor Whisper, you may also need:")
            print("  pip install torch torchvision torchaudio")
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("YouTube Video Transcription Tool")
    print("=" * 50)
    
    video_url = input("\nEnter YouTube video URL: ")
    output_filename = input("Enter output filename (press Enter for 'transcript.txt'): ").strip()
    
    if not output_filename:
        output_filename = 'transcript.txt'
    
    print("\nModel size options:")
    print("  tiny  - Fastest (~1GB), least accurate")
    print("  base  - Good balance (~1GB, recommended)")
    print("  small - Better accuracy (~2GB)")
    print("  medium - Great accuracy (~5GB)")
    print("  large - Best accuracy (~10GB, very slow)")
    
    model = input("Choose model size (press Enter for 'base'): ").strip().lower()
    if model not in ['tiny', 'base', 'small', 'medium', 'large']:
        model = 'base'
    
    print("\nStarting transcription...")
    transcribe_youtube_video(video_url, output_filename, model)