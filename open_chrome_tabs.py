#!/usr/bin/env python3
"""
Tool untuk membuka multiple tab di Chrome sesuai dengan list URL
"""

import subprocess
import sys
import os
import re
from pathlib import Path

# Fix encoding untuk Windows terminal
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


def find_chrome_path():
    """Mencari path Chrome di Windows"""
    possible_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe"),
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    # Coba cari di PATH
    try:
        result = subprocess.run(
            ["where", "chrome.exe"],
            capture_output=True,
            text=True,
            shell=True
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip().split('\n')[0]
    except:
        pass
    
    return None


def open_urls_in_chrome(urls, chrome_path=None):
    """Membuka list URL di Chrome dengan tab terpisah"""
    if chrome_path is None:
        chrome_path = find_chrome_path()
    
    if chrome_path is None:
        print("❌ Chrome tidak ditemukan! Pastikan Chrome sudah terinstall.")
        return False
    
    if not urls:
        print("❌ Tidak ada URL yang diberikan!")
        return False
    
    print(f"🚀 Membuka {len(urls)} tab di Chrome...")
    print(f"📍 Path Chrome: {chrome_path}\n")
    
    # Buka setiap URL di tab terpisah
    for i, url in enumerate(urls, 1):
        url = url.strip()
        if not url:
            continue
        
        # Pastikan URL punya protocol
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        try:
            print(f"  [{i}/{len(urls)}] Membuka: {url}")
            subprocess.Popen(
                [chrome_path, url],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception as e:
            print(f"  ❌ Error membuka {url}: {e}")
    
    print(f"\n✅ Selesai! {len(urls)} tab sudah dibuka.")
    return True


def extract_urls(text):
    """Extract URL dari teks menggunakan regex, abaikan teks lain"""
    # Pattern untuk mendeteksi URL (http:// atau https://)
    # Match URL yang dimulai dengan http:// atau https://
    url_pattern = r'https?://[^\s<>"\'\)]+'
    urls = re.findall(url_pattern, text)
    
    # Bersihkan URL dari karakter yang tidak valid di akhir (seperti titik, koma, dll)
    cleaned_urls = []
    for url in urls:
        # Hapus karakter trailing yang tidak valid untuk URL
        url = url.rstrip('.,;:!?)')
        # Skip URL yang mengandung gsocket.io
        if url and 'gsocket.io' not in url.lower():
            cleaned_urls.append(url)
    
    return cleaned_urls


def read_urls_from_file(file_path):
    """Membaca list URL dari file, extract URL dari setiap baris"""
    urls = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Extract semua URL dari seluruh konten file
            urls = extract_urls(content)
        
        # Hapus duplikat sambil maintain urutan
        seen = set()
        unique_urls = []
        for url in urls:
            if url not in seen:
                seen.add(url)
                unique_urls.append(url)
        
        return unique_urls
    except FileNotFoundError:
        print(f"❌ File tidak ditemukan: {file_path}")
        return []
    except Exception as e:
        print(f"❌ Error membaca file: {e}")
        return []


def main():
    """Main function"""
    if len(sys.argv) < 2:
        print("""
🔧 Tool untuk Membuka Multiple Tab di Chrome

Cara Pakai:
  1. Dari command line dengan URL langsung:
     python open_chrome_tabs.py url1 url2 url3 ...
  
  2. Dari file:
     python open_chrome_tabs.py --file urls.txt
  
  3. Dari file dengan path custom:
     python open_chrome_tabs.py --file "C:\\path\\to\\urls.txt"

Contoh file urls.txt:
  https://google.com
  https://github.com
  https://stackoverflow.com
  # Ini komentar, akan di-skip
        """)
        sys.exit(1)
    
    urls = []
    
    # Cek apakah menggunakan file
    if sys.argv[1] == '--file' or sys.argv[1] == '-f':
        if len(sys.argv) < 3:
            print("❌ Harap berikan path file!")
            sys.exit(1)
        
        file_path = sys.argv[2]
        urls = read_urls_from_file(file_path)
        
        if not urls:
            print("❌ Tidak ada URL yang ditemukan di file!")
            sys.exit(1)
    else:
        # Ambil URL dari command line arguments
        # Gabungkan semua argumen menjadi satu string
        args_text = ' '.join(sys.argv[1:])
        # Extract URL dari argumen
        urls = extract_urls(args_text)
        
        if not urls:
            print("❌ Tidak ada URL yang ditemukan di argumen!")
            sys.exit(1)
    
    # Buka URLs
    success = open_urls_in_chrome(urls)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

