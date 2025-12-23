import re
from youtube_transcript_api import YouTubeTranscriptApi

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

def get_transcript(video_url, output_file='transcript.txt'):
    """
    Download transcript from YouTube video and save to file
    
    Args:
        video_url: YouTube video URL or video ID
        output_file: Name of output text file (default: transcript.txt)
    """
    try:
        # Extract video ID from URL
        video_id = extract_video_id(video_url)
        
        if not video_id:
            video_id = video_url
        
        print(f"Fetching transcript for video ID: {video_id}")
        
        # Create an instance and get list of available transcripts
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        
        # Try to get English transcript first, otherwise get any available
        try:
            transcript = transcript_list.find_transcript(['en'])
            print("Using English transcript")
        except:
            # Get the first available transcript
            available = transcript_list._manually_created_transcripts
            if not available:
                available = transcript_list._generated_transcripts
            
            if available:
                lang_code = list(available.keys())[0]
                transcript = available[lang_code]
                print(f"Using transcript in language: {transcript.language}")
            else:
                raise Exception("No transcripts available for this video")
        
        # Fetch the actual transcript data
        transcript_data = transcript.fetch()
        
        # Combine all text segments
        full_transcript = '\n'.join([entry['text'] for entry in transcript_data])
        
        # Add .txt extension if not present
        if not output_file.endswith('.txt'):
            output_file += '.txt'
        
        # Save to file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(full_transcript)
        
        print(f"✓ Transcript saved to '{output_file}'")
        print(f"Total characters: {len(full_transcript)}")
        
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()

# Example usage
if __name__ == "__main__":
    video_url = input("Enter YouTube video URL: ")
    output_filename = input("Enter output filename (press Enter for 'transcript.txt'): ").strip()
    
    if not output_filename:
        output_filename = 'transcript.txt'
    
    get_transcript(video_url, output_filename)