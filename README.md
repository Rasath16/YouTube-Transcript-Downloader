# YouTube Transcript Downloader

A Python tool to download and transcribe YouTube videos, even those without subtitles.

## Features

- Download transcripts from YouTube videos with existing captions
- Transcribe videos without captions using OpenAI's Whisper AI
- Save transcripts as text files
- Multiple Whisper model sizes for different accuracy/speed tradeoffs

## Installation

1. Clone this repository:

```bash
git clone https://github.com/yourusername/youtube-transcript-downloader.git
cd youtube-transcript-downloader
```

2. Install required packages:

```bash
pip install youtube-transcript-api openai-whisper yt-dlp torch
```

## Usage

### For videos WITH captions:

```bash
python subtitle_extractor.py
```

Enter the YouTube URL when prompted. The transcript will be saved instantly.

### For videos WITHOUT captions:

```bash
python whisper_transcriber.py
```

Enter the YouTube URL and choose a model size. The video will be downloaded and transcribed using AI.

## Model Sizes

- **tiny** - Fastest, least accurate (~1GB)
- **base** - Good balance, recommended (~1GB)
- **small** - Better accuracy (~2GB)
- **medium** - Great accuracy (~5GB)
- **large** - Best accuracy, slowest (~10GB)

## Requirements

- Python 3.8+
- youtube-transcript-api
- openai-whisper
- yt-dlp
- torch

## Notes

- First run will download the Whisper model (may take a few minutes)
- Transcription time depends on video length and chosen model
- Videos with captions are processed instantly
- Videos without captions require AI transcription (takes longer)

## License

MIT License
