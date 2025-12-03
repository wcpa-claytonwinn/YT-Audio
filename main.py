# pip install yt-dlp
import yt_dlp

# --- User Configuration ---
# PASTE YOUR YOUTUBE LINK INSIDE THE QUOTES
video_url = 'https://www.youtube.com/watch?v=BAoqkDuTA-4&list=RDBAoqkDuTA-4&start_radio=1&t=4107s'
# --------------------------

# Set the options for yt-dlp
ydl_opts = {
    'format': 'bestaudio/best',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'm4a',
        'preferredquality': '192',
    }],
    'outtmpl': '%(title)s.%(ext)s',
}

try:
    print(f"Connecting to YouTube...")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print("Downloading...")
        ydl.download([video_url])
        print("Download finished.")

except Exception as e:
    print(f"\n--- An Unexpected Error Occurred ---")
    print(f"Error details: {e}")
