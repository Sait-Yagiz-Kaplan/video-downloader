import tkinter as tk
from tkinter import filedialog
from pytube import YouTube

ekran = tk.Tk()
ekran.title("Tai Video Downloader")
ekran.geometry("600x700")

def download_video():
    video_url = giris.get()
    yt = YouTube(video_url)
    video = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc().first()

    dosya_yolu = r"D:/Fizik 2/Manyetizma"
    dosya_adi = filedialog.asksaveasfilename(initialdir=dosya_yolu, title="Dosya Kaydet", filetypes=(("Video Dosyaları", "*.mp4"), ("Tüm Dosyalar", "*.*")))

    if dosya_adi:
        video.download(filename=dosya_adi)
        indirme_mesaji = tk.Label(ekran, text="Video başarıyla indirildi!", fg="green")
        indirme_mesaji.place(x=250, y=120)

giris = tk.Entry(ekran, width=30)
giris.place(x=160, y=20)

indir = tk.Button(ekran, text="İndir", command=download_video)
indir.place(x=260, y=80)

ekran.mainloop()
