# Video Downloader

Tkinter arayüzlü bir Python denemesi. Girilen YouTube bağlantısı için uygun bir MP4 akışı arar ve dosya kaydetme penceresini açar. Yalnızca indirme hakkınız olan içeriklerle kullanın.

## Kurulum ve çalıştırma

Python 3, Tkinter ve grafik masaüstü gerekir. Ağ bağlantısı denenecek video için gereklidir. Depo kökünden çalıştırın.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python 'video downloader/main.py'
```

Windows’ta `.venv/bin/python` yerine `.venv\Scripts\python.exe` kullanın.

Uygulama [`video downloader/main.py`](video%20downloader/main.py) dosyasındadır. Kaydetme penceresinin başlangıç dizini Windows’a özgü bir yola ayarlanmıştır. Hedef klasörü kaydetme penceresinden seçin. Akış erişimi, `pytube` ile YouTube arasındaki uyumluluğa ve videonun kullanılabilirliğine bağlıdır.
