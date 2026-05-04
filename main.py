import yt_dlp

def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio[ext=m4a]/bestaudio/best',
        'outtmpl': 'downloads/%(title)s.%(ext)s',

        
        'extractor_args': {
            'youtube': {
                'player_client': ['android']
            }
        },

        'http_headers': {
            'User-Agent': 'Mozilla/5.0',
        },

        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

url = input("Masukkan URL: ")
download_audio(url)