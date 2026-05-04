# 🎵 YouTube Audio Downloader (Offline MP3 Converter)

A simple Python-based tool to download audio from YouTube and convert it into MP3 for offline listening.

---

## 🚀 Features

* Download audio from YouTube videos
* Convert audio to MP3 format
* Save files locally for offline use
* Simple CLI (Command Line Interface)

---

## 🛠️ Tech Stack

* Python
* yt-dlp
* FFmpeg

---

## 📦 Installation

### 1. Clone Repository

```bash
git clone https://github.com/username/your-repo.git
cd your-repo
```

---

### 2. Install Dependencies

Install yt-dlp:

```bash
pip install yt-dlp
```

---

### 3. Install FFmpeg

Download FFmpeg from official source and extract it.

Make sure `ffmpeg.exe` is inside:

```
C:\ffmpeg-xxxx\bin
```

Add it to PATH:

```
C:\ffmpeg-xxxx\bin
```

Test installation:

```bash
ffmpeg -version
```

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

Then input YouTube URL:

```
Masukkan URL: https://youtu.be/xxxx
```

---

## 📁 Output

Downloaded files will be saved in:

```
/downloads
```

---

## ⚠️ Notes

* This project is for educational purposes only.
* Some videos may not be downloadable due to restrictions from YouTube.
* YouTube may change their system, which can cause errors.

---

## 🧠 Future Improvements

* GUI interface
* Playlist download support
* Metadata tagging (title, artist)
* Database integration

---

## 👨‍💻 Author

* Your Name

---

## ⭐ License

MIT License
