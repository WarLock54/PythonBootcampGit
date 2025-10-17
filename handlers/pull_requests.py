import os
import requests

def get_pull_requests(state='open'):
    """
    Belirtilen state'e göre boto/boto3 deposundan pull request'leri çeker.
    """
    # Ortam değişkenlerinden GitHub token'ını al
    token = os.getenv('TOKEN')
    
    # YENİ: Token'ın bulunup bulunmadığını terminale yazdıralım.
    if not token:
        print("--- HATA: TOKEN ortam değişkeni bulunamadı! Lütfen 'export TOKEN=...' komutunu kontrol edin. ---")
        return []
    else:
        print("--- Token başarıyla bulundu. API isteği yapılıyor... ---")

    # GitHub API adresi
    url = "https://api.github.com/repos/boto/boto3/pulls"

    # Kimlik doğrulama için gerekli header bilgisi
    headers = {
        'Authorization': f'token {token}', # 'Bearer' yerine 'token' kullanımı da yaygındır ve çalışır
        'Accept': 'application/vnd.github.v3+json',
    }

    # API isteği için gerekli parametreler
    params = {
        'state': state,
        'per_page': 100,
    }

    try:
        # API'ye GET isteği gönder
        response = requests.get(url, headers=headers, params=params)
        
        # YENİ: Yanıtın durum kodunu yazdıralım (200 başarılı demek).
        print(f"--- GitHub API Yanıt Kodu: {response.status_code} ---")
        
        # Hatalı durum kodları (4xx veya 5xx) için bir istisna fırlat
        response.raise_for_status()

        # Gelen JSON yanıtını işle
        pulls_data = response.json()
        
        # YENİ: Başarılı olursa kaç PR bulunduğunu yazdıralım.
        print(f"--- {len(pulls_data)} adet pull request bulundu. ---")

        # Veriyi şablonun beklediği formata dönüştür
        formatted_pulls = []
        for pr in pulls_data:
            formatted_pulls.append({
                "num": pr.get("number"),
                "title": pr.get("title"),
                "link": pr.get("html_url")
            })
        
        return formatted_pulls

    except requests.exceptions.RequestException as e:
        # YENİ: Hata mesajını daha anlaşılır hale getirelim.
        print(f"--- API İSTEĞİ SIRASINDA KRİTİK HATA: {e} ---")
        print("--- Lütfen token'ınızın geçerli ve 'public_repo' iznine sahip olduğundan emin olun. ---")
        return []