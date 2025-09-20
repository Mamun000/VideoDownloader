# 🎬 Universal Video Downloader  

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python)  
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask)  
![yt-dlp](https://img.shields.io/badge/yt--dlp-Library-orange?style=for-the-badge)  
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)  

A **powerful and simple video downloader** built with **Flask + yt-dlp + FFmpeg**.  
Download videos in the **highest available quality with merged audio** from platforms like **YouTube, Instagram, Facebook, Twitter, and more** — all from a clean **web interface**.  

---

## ✨ Features
- 🎥 Download **best video + best audio** automatically.  
- 🌍 Supports **multiple platforms** via `yt-dlp`.  
- ⚡ One-click web app — no CLI needed.  
- 📦 Build your own **standalone `.exe`** (Windows).  
- 🎶 Outputs MP4 (compatible with **all media players**, including Windows Media Player & VLC).  
- 🖥️ Runs on **Windows / Linux / macOS**.  

---

## 📸 Preview  
> _(Add your own screenshots here later)_  

Example UI:  

```
+--------------------------------+
|   Paste video URL here...      |
|   [ Download ]                 |
+--------------------------------+
```

---

## 🛠️ Installation  

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/universal-video-downloader.git
cd universal-video-downloader
```

### 2️⃣ Create Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Install FFmpeg
- Download from [FFmpeg.org](https://ffmpeg.org/download.html)  
- Add `ffmpeg/bin` to your **system PATH**  
- Verify:
```bash
ffmpeg -version
```

### 5️⃣ Run the App
```bash
python app.py
```
The app will automatically open in your browser:  
👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)  

---

## 📦 Build Executable (Optional)
Want to use without running Python each time? Build an `.exe` (Windows):  
```bash
pyinstaller --noconfirm --onefile --add-data "templates;templates" app.py
```

The executable will be available in the `dist/` folder.  

---

## 📂 Project Structure
```
universal-video-downloader/
│── app.py              # Main Flask app
│── templates/
│   └── index.html      # Web UI
│── downloads/          # Saved videos
│── requirements.txt    # Dependencies
│── README.md           # Documentation
```

---

## ⚖️ Disclaimer  
🚨 **Important Notice**  
This project is provided **for personal and educational purposes only**.  

Downloading videos may violate the **Terms of Service (ToS)** of certain platforms.  
The author is **not responsible** for any misuse of this tool.  
Always respect **copyright laws** and platform policies.  

---

## 📜 License
This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.  

---

## 💡 Contributing
Pull requests are welcome! If you’d like to improve the project (UI, features, bug fixes), feel free to fork and submit a PR.  

---

## 👨‍💻 Author
Developed with ❤️ by **[Sk Mamun Islam](https://github.com/Mamun000)**  
