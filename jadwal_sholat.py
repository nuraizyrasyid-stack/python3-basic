import requests
from datetime import datetime, timedelta

def get_prayer_times(city, country, date_str):
    """
    Mengambil jadwal sholat dari Aladhan API berdasarkan kota, negara, dan tanggal.
    
    Args:
        city (str): Nama kota.
        country (str): Nama negara.
        date_str (str): Tanggal dalam format DD-MM-YYYY.
        
    Returns:
        dict/None: Data jadwal sholat jika berhasil, None jika gagal.
    """
    
    # Endpoint untuk mengambil data jadwal sholat berdasarkan tanggal dan kota/negara
    # Method=20 adalah Isna, metode yang umum.
    base_url = "https://api.aladhan.com/v1/timingsByCity"
    
    # Membangun parameter query
    params = {
        'city': city,
        'country': country,
        'method': 20,
        'date': date_str
    }
    
    print(f"\n[INFO] Mengambil data jadwal sholat untuk {city}, {country} pada {date_str}...")
    
    try:
        # Melakukan permintaan HTTP GET
        response = requests.get(base_url, params=params)
        response.raise_for_status() # Akan memicu exception untuk status error (4xx atau 5xx)
        
        # Mengurai JSON response
        data = response.json()
        
        # Cek apakah status API sukses
        if data.get('code') == 200:
            return data['data']
        else:
            print(f"[ERROR] Gagal mengambil data. Pesan API: {data.get('status', 'Data tidak ditemukan atau nama kota/negara salah.')}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Gagal melakukan permintaan API: {e}")
        return None
    except Exception as e:
        print(f"[ERROR] Terjadi kesalahan tak terduga: {e}")
        return None

def display_prayer_times(data, city, country):
    """
    Menampilkan jadwal sholat dalam format tabel sederhana.
    
    Args:
        data (dict): Data jadwal sholat yang sudah di-parsing.
    """
    
    # Mengambil data waktu sholat (Timings) dan informasi tanggal (Date)
    timings = data['timings']
    date_info = data['date']
    
    # --- MENAMPILKAN OUTPUT TERSTRUKTUR (TABEL) ---
    print("\n" + "=" * 45)
    print("🕌 JADWAL SHOLAT")
    print("-" * 45)
    print(f"Kota: {city}, {country}")
    print(f"Tanggal Masehi: {date_info['readable']}")
    print(f"Tanggal Hijriah: {date_info['hijri']['day']} {date_info['hijri']['month']['en']} {date_info['hijri']['year']}")
    print("=" * 45)
    
    # Header Tabel
    print(f"| {'Sholat':<15} | {'Waktu (24h)':<25} |")
    print("-" * 45)
    
    # Menampilkan jadwal sholat utama
    # Menggunakan f-string untuk merapikan output
    print(f"| {'Imsak':<15} | {timings['Imsak']:<25} |")
    print(f"| {'Subuh (Fajr)':<15} | {timings['Fajr']:<25} |")
    print(f"| {'Dzuhur (Dhuhr)':<15} | {timings['Dhuhr']:<25} |")
    print(f"| {'Ashar (Asr)':<15} | {timings['Asr']:<25} |")
    print(f"| {'Maghrib':<15} | {timings['Maghrib']:<25} |")
    print(f"| {'Isya (Isha)':<15} | {timings['Isha']:<25} |")
    print("-" * 45)

def main():
    """
    Fungsi utama program.
    """
    print("--- Program Jadwal Sholat Harian ---")
    
    # --- FITUR TAMBAHAN 1: INPUT DARI PENGGUNA ---
    city_input = input("Masukkan Nama Kota (e.g., Jakarta): ").strip().title()
    country_input = input("Masukkan Nama Negara (e.g., Indonesia): ").strip().title()
    
    if not city_input or not country_input:
        print("[EXIT] Input kota atau negara tidak boleh kosong.")
        return

    # 1. Jadwal untuk HARI INI
    today = datetime.now()
    today_date_str = today.strftime("%d-%m-%Y")
    
    today_data = get_prayer_times(city_input, country_input, today_date_str)
    
    if today_data:
        display_prayer_times(today_data, city_input, country_input)
        
    # 2. Jadwal untuk HARI BERIKUTNYA (Besok)
    # --- FITUR TAMBAHAN 2: PERHITUNGAN TANGGAL SEDERHANA ---
    
    # Menghitung tanggal besok
    tomorrow = today + timedelta(days=1)
    tomorrow_date_str = tomorrow.strftime("%d-%m-%Y")
    
    tomorrow_data = get_prayer_times(city_input, country_input, tomorrow_date_str)
    
    if tomorrow_data:
        # Panggil fungsi tampilkan data lagi
        display_prayer_times(tomorrow_data, city_input, country_input)
        
    print("\n--- Program Selesai ---")

if __name__ == "__main__":
    main()