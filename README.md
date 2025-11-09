# Chrome Tab Opener Tool

Tool sederhana untuk membuka multiple tab di Chrome sesuai dengan list URL.

## Cara Pakai

### 1. Dari Command Line (URL langsung)

```bash
python open_chrome_tabs.py https://google.com https://github.com https://stackoverflow.com
```

### 2. Dari File

Buat file `urls.txt` dengan list URL (satu URL per baris):

```
https://google.com
https://github.com
https://stackoverflow.com
https://youtube.com
```

Kemudian jalankan:

```bash
python open_chrome_tabs.py --file urls.txt
```

atau

```bash
python open_chrome_tabs.py -f urls.txt
```

### 3. File dengan Path Custom

```bash
python open_chrome_tabs.py --file "C:\path\to\your\urls.txt"
```

## Fitur

- ✅ Membuka multiple tab sekaligus
- ✅ Auto-detect path Chrome di Windows
- ✅ Support komentar di file (baris yang dimulai dengan `#`)
- ✅ Auto-tambahkan `https://` jika URL tidak punya protocol
- ✅ Skip baris kosong

## Requirements

- Python 3.6+
- Google Chrome terinstall

## Contoh File URLs

File `urls.txt` sudah disediakan sebagai contoh. Edit sesuai kebutuhan.

