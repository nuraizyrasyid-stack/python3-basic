import requests
import json 

def get_countries_data():
    """
    Mengambil data negara (nama, ibu kota, populasi) dari REST Countries API.
    Memastikan koneksi dan mem-parsing data JSON.
    """
    
    
    URL = "https://restcountries.com/v3.1/all?fields=name,capital,population"
    
    print("[INFO] Mengambil data negara...")
    
    try:
        
        response = requests.get(URL)
        
       
        response.raise_for_status() 
        
       
        data_json = response.json()
        
        print(f"[INFO] Data berhasil diambil: {len(data_json)} negara ditemukan.")
        return data_json
        
    except requests.exceptions.RequestException as e:
      
        print(f"[ERROR] Gagal koneksi ke API: {e}")
        return None

def sort_by_population(countries_list):
    """
    Mengurutkan list negara berdasarkan populasi dari yang terbesar ke terkecil.
    Ini adalah implementasi Fitur Tambahan: Sorting Data.
    
    Args:
        countries_list (list): List dari dictionary data negara.
        
    Returns:
        list: List data negara yang sudah diurutkan.
    """
    
    
    sorted_list = sorted(
        countries_list, 
        key=lambda country: country.get('population', 0), 
        reverse=True
    )
    return sorted_list

def display_countries(countries_list, title):
    """
    Menampilkan data negara dalam format tabel yang terstruktur dan rapi.
    
    Args:
        countries_list (list): List data negara yang sudah diurutkan.
        title (str): Judul yang akan ditampilkan di atas tabel.
    """
    
    
    top_n = 10 
    
    print("\n" + "=" * 80)
    print(f"🌍 {title} (Menampilkan {top_n} Teratas)".center(80))
    print("=" * 80)
    
    header = f"| {'No':<3} | {'Negara':<30} | {'Ibu Kota':<20} | {'Populasi (Juta)':<15} |"
    print(header)
    print("-" * 80)
    
    
    for i, country in enumerate(countries_list[:top_n]):
        
        nama_negara = country['name'].get('common', 'N/A')
        
       
        ibu_kota = country.get('capital', ['N/A'])[0] 
        
        
        populasi_juta = f"{country.get('population', 0) / 1000000:,.2f}" 
        
        
        row = f"| {i+1:<3} | {nama_negara:<30} | {ibu_kota:<20} | {populasi_juta:<15} |"
        print(row)
        
    print("=" * 80)

def main():
    """Fungsi utama untuk mengendalikan alur program."""
    
    
    raw_data = get_countries_data()
    
    if not raw_data:
        print("\nProgram dihentikan karena gagal mendapatkan data.")
        return 
        
   
    sorted_data = sort_by_population(raw_data)
    
    
    display_countries(sorted_data, "DATA NEGARA DENGAN POPULASI TERBESAR DI DUNIA")


if __name__ == "__main__":
    main()