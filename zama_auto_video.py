import requests
from bs4 import BeautifulSoup
import textwrap
import subprocess
import os
import tempfile
from gtts import gTTS

def fetch_text(url):
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    blocks = []
    for tag in soup.find_all(["h1", "h2", "h3", "p"]):
        t = tag.get_text(" ", strip=True)
        if len(t) > 5:
            blocks.append(t)
    return blocks

def save_audio(text, path):
    gTTS(text, lang='en').save(path)

def generate_video(url):
    print("Fetching text...")
    blocks = fetch_text(url)
    full_text = ". ".join(blocks)

    print("Generating TTS...")
    audio_path = "voice.mp3"
    save_audio(full_text, audio_path)

    print("Generating text file for FFmpeg subtitles...")
    with open("slides.txt", "w") as f:
        for i, t in enumerate(blocks):
            f.write(t.replace("\n", " ") + "\n---\n")

    print("Generating video using FFmpeg...")
    cmd = [
        "ffmpeg",
        "-f", "lavfi", "-i", "color=c=black:s=1920x1080:d=10",
        "-vf", "drawtext=textfile=slides.txt:fontcolor=white:fontsize=40:x=100:y=100",
        "-i", audio_path,
        "-c:v", "libx264",
        "-c:a", "aac",
        "-shortest",
        "zama_video.mp4"
    ]

    subprocess.run(cmd, check=True)
    print("VIDEO READY: zama_video.mp4")

if __name__ == "__main__":
    generate_video("https://www.zama.org/blog")
