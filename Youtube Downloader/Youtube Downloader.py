import customtkinter as ctk
import subprocess, sys, threading, re, os

# ---------- Yardımcılar ----------
def fix_url(url: str) -> str:
    url = url.strip()
    if not url.startswith("http"):
        url = "https://" + url.lstrip(".")
    if "www." not in url and "youtube.com" in url:
        url = url.replace("youtube.com", "www.youtube.com")
    return url

def format_from_choice(choice: str) -> str:
    # GÜNCELLEME BURADA YAPILDI:
    # Artık "Windows'un sevdiği" MP4 (video) + m4a (ses) formatlarını zorluyoruz.
    # [ext=mp4] ve [ext=m4a] ekleri sayesinde Opus yerine AAC ses inecek.
    mapping = {
        "Best (var olan en iyi)": "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4] / bv*+ba/best",
        "1080p": "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080][ext=mp4] / bv*+ba/best",
        "720p": "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720][ext=mp4] / bv*+ba/best",
        "Sadece Ses (m4a)": "bestaudio[ext=m4a]/bestaudio"
    }
    return mapping.get(choice, "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]")

# ---------- İndirme işi (thread içinde) ----------
def run_download(url: str, out_dir: str, fmt: str, on_progress, on_done, on_error):
    try:
        # Çıktı şablonu
        output_tmpl = os.path.join(out_dir, "%(title)s.%(ext)s")

        # 1. FFmpeg yolunu bul
        if getattr(sys, 'frozen', False):
            script_dir = os.path.dirname(sys.executable)
        else:
            script_dir = os.path.dirname(os.path.abspath(__file__))
        
        ffmpeg_path = os.path.join(script_dir, "ffmpeg.exe")

        # 2. Komutu hazırla
        # Not: --merge-output-format mp4 hala kalsın, garanti olsun.
        cmd = [sys.executable, "-m", "yt_dlp",
               "-f", fmt,
               "--merge-output-format", "mp4",
               "--ffmpeg-location", ffmpeg_path,
               "-o", output_tmpl,
               "--newline",
               url]

        startupinfo = None
        if os.name == 'nt':
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        # 3. İşlemi başlat
        with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, 
                              text=True, startupinfo=startupinfo) as proc:
            for line in proc.stdout:
                m = re.search(r"(\d{1,3}\.?\d*)%", line)
                if m:
                    try:
                        pct = float(m.group(1)) / 100.0
                        on_progress(pct, line.strip())
                    except:
                        pass
                
                if "Destination:" in line or "Merging formats" in line:
                    on_progress(None, line.strip())
                elif "ffmpeg not found" in line.lower():
                     raise Exception("FFmpeg dosyası bulunamadı! Lütfen ffmpeg.exe'yi python dosyasının yanına koyun.")

            ret = proc.wait()
            if ret == 0:
                on_done("✅ İndirme ve Birleştirme Tamamlandı!")
            else:
                on_error("İşlem hatası (FFmpeg eksik olabilir).\nDetay: " + (line if line else ""))

    except Exception as e:
        on_error(str(e))

# ---------- GUI ----------
ctk.set_appearance_mode("black")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("900x600")
app.title("YouTube Downloader")

# URL
url_entry = ctk.CTkEntry(app, placeholder_text="YouTube link", width=700)
url_entry.pack(pady=(16, 8))

# Ayarlar satırı
row = ctk.CTkFrame(app)
row.pack(pady=6)

format_combo = ctk.CTkComboBox(
    row,
    values=["Best", "1080p", "720p", "Only Voice"],
    width=220
)
format_combo.set("Best")
format_combo.grid(row=0, column=0, padx=6, pady=6)

out_dir = ctk.StringVar(value=os.getcwd())

def choose_folder():
    folder = ctk.filedialog.askdirectory()
    if folder:
        out_dir.set(folder)
        folder_label.configure(text=folder)

choose_btn = ctk.CTkButton(row, text="Select Folder", command=choose_folder)
choose_btn.grid(row=0, column=1, padx=6, pady=6)

folder_label = ctk.CTkLabel(row, text=out_dir.get(), width=350)
folder_label.grid(row=0, column=2, padx=6, pady=6)

# İndir butonu
download_button = ctk.CTkButton(app, text="Download")
download_button.pack(pady=10)

# Progress
progress = ctk.CTkProgressBar(app, width=200)
progress.set(0)
progress.pack(pady=(10, 4))

status_label = ctk.CTkLabel(app, text="")
status_label.pack()

# ---------- Event handlers ----------
downloading = False

def ui_set_status(msg: str):
    status_label.configure(text=msg)

def ui_set_progress(pct: float | None, msg: str | None = None):
    if pct is not None:
        progress.set(pct)
    if msg:
        if len(msg) > 80: msg = msg[:77] + "..."
        status_label.configure(text=msg)

def start_download():
    global downloading
    if downloading:
        return
    url = fix_url(url_entry.get())
    if not url:
        ui_set_status("Lütfen geçerli bir URL gir.")
        return
    fmt = format_from_choice(format_combo.get())
    out = out_dir.get() or os.getcwd()

    downloading = True
    progress.set(0)
    ui_set_status("Başlatılıyor...")
    download_button.configure(state="disabled")

    def bg():
        run_download(
            url, out, fmt,
            on_progress=lambda p, m: app.after(0, ui_set_progress, p, m),
            on_done=lambda m: app.after(0, finish_ok, m),
            on_error=lambda m: app.after(0, finish_err, m),
        )

    threading.Thread(target=bg, daemon=True).start()

def finish_ok(msg):
    global downloading
    downloading = False
    download_button.configure(state="normal")
    ui_set_status(msg)
    progress.set(1)

def finish_err(msg):
    global downloading
    downloading = False
    download_button.configure(state="normal")
    ui_set_status("Hata: " + msg)

download_button.configure(command=start_download)

app.mainloop()