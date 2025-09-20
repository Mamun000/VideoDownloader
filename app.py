from flask import Flask, render_template, request, send_file
import yt_dlp
import os
import webbrowser
import threading
import sys

app = Flask(__name__)

# Base directory for downloads (works in script or PyInstaller exe)
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DOWNLOAD_FOLDER = os.path.join(BASE_DIR, "downloads")
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form["url"]

        # yt-dlp options for best video+audio merged
        ydl_opts = {
            "format": "bestvideo+bestaudio/best",
            "merge_output_format": "mp4",
            "postprocessors": [{
                "key": "FFmpegVideoConvertor",
                "preferedformat": "mp4"
            }],
            "outtmpl": os.path.join(DOWNLOAD_FOLDER, "%(title)s.%(ext)s")
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)
                # Ensure mp4 extension
                filename = os.path.splitext(filename)[0] + ".mp4"

            return send_file(filename, as_attachment=True, download_name=os.path.basename(filename))
        except Exception as e:
            return f"Error downloading video: {str(e)}"

    return render_template("index.html")


def run_flask():
    app.run(debug=False, port=5000)


if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    webbrowser.open("http://127.0.0.1:5000/")
    input("Press CTRL+C to quit...\n")
