from tkinter import *
from tkinter import filedialog, messagebox
import yt_dlp
import threading
import os

def browse_location():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        download_path.set(folder_selected)

def download_video():
    url = link.get().strip()
    choice = download_choice.get()
    path = download_path.get()

    if not url or not ("youtube.com" in url or "youtu.be" in url):
        messagebox.showerror("Invalid URL", "Enter a valid YouTube video URL.")
        return
    if not path:
        messagebox.showerror("No Folder", "Please select a download location.")
        return

    status_var.set("Starting download... Please wait.")

    def run_download():
        try:
            if choice == "video":
                ydl_opts = {
                    'format': 'bestvideo+bestaudio',
                    'outtmpl': os.path.join(path, '%(title)s.%(ext)s'),
                    'merge_output_format': 'mp4'
                }
            elif choice == "audio":
                ydl_opts = {
                    'format': 'bestaudio',
                    'outtmpl': os.path.join(path, '%(title)s.%(ext)s'),
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '192',
                    }],
                }
            elif choice == "both":
                ydl_opts = {
                    'format': 'best',
                    'outtmpl': os.path.join(path, '%(title)s.%(ext)s')
                }
            else:
                messagebox.showerror("Invalid Choice", "Please select an option.")
                return

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            status_var.set("✅ Download completed successfully!")
        except Exception as e:
            status_var.set("❌ Download failed.")
            messagebox.showerror("Error", str(e))

    threading.Thread(target=run_download).start()

# GUI Setup
root = Tk()
root.geometry('600x400')
root.title("YouTube Downloader - Audio/Video/Both")

Label(root, text="🎬 YouTube URL", font='Arial 12').pack(pady=5)
link = StringVar()
Entry(root, textvariable=link, width=60).pack(pady=5)

Label(root, text="📥 Choose Download Type", font='Arial 12').pack(pady=5)
download_choice = StringVar(value="video")
Radiobutton(root, text="Only Video", variable=download_choice, value="video").pack()
Radiobutton(root, text="Only Audio", variable=download_choice, value="audio").pack()
Radiobutton(root, text="Video + Audio", variable=download_choice, value="both").pack()

Label(root, text="📁 Download Location", font='Arial 12').pack(pady=10)
download_path = StringVar()
Entry(root, textvariable=download_path, width=45).pack(side=LEFT, padx=(50,5))
Button(root, text="Browse", command=browse_location).pack(side=LEFT)

Label(root, text="", font='Arial 10').pack(pady=5)
Button(root, text="Download", font='Arial 12 bold', command=download_video).pack(pady=15)

status_var = StringVar()
status_label = Label(root, textvariable=status_var, font='Arial 12 italic', fg='blue')
status_label.pack(pady=5)

root.mainloop()
