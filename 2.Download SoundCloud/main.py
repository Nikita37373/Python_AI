import yt_dlp

def download_soundcloud_audio(url, output_path='.'):

    ydl_opts = {
        'format': 'bestaudio/best',  # Prioritize best audio quality
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',  # Output template
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',  # Convert to MP3
            'preferredquality': '192', # Set MP3 quality
        }],
        'noplaylist': True,  # Download only the single track if it's a playlist URL
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    print(f"Downloaded audio from {url} to {output_path}")

if __name__ == "__main__":
    soundcloud_url = "https://soundcloud.com/vika-zaytseva-448947446/4mipzelxx0g0" # Replace with your SoundCloud URL
    download_directory = "./downloads" # Specify your desired output directory

    download_soundcloud_audio(soundcloud_url, download_directory)