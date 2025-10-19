import os
import requests

# Ortam değişkeninden (environment variable) TOKEN'ı alıyoruz.
TOKEN = os.getenv("TOKEN")
HEADERS = {'Authorization': f'Bearer {TOKEN}'}
API_URL = "https://api.github.com/repos/boto/boto3/pulls"


def get_pull_requests(state):
    """
    GitHub API'sinden boto/boto3 deposuna ait pull request'leri çeker.

    Example of return:
    [
        {"title": "Add useful stuff", "num": 56, "link": "https://github.com/boto/boto3/pull/56"},
        {"title": "Fix something", "num": 57, "link": "https://github.com/boto/boto3/pull/57"},
    ]
    """

    # API'ye gönderilecek parametreleri hazırlıyoruz.
    # state: 'open' veya 'closed' olabilir.
    # per_page: Bir sayfada kaç sonuç gösterileceğini belirtir.
    params = {
        'state': state,
        'per_page': 100
    }

    try:
        # API'ye GET isteği atıyoruz. 
        # headers: Kimlik doğrulama için TOKEN'ı içerir.
        # params: Sorgu parametrelerini (state, per_page) içerir.
        response = requests.get(API_URL, headers=HEADERS, params=params)
        
        # Eğer istek başarısız olursa (örn: 404, 500), bir hata fırlatır.
        response.raise_for_status()
        
        # Gelen JSON verisini Python listesine çeviriyoruz.
        pull_requests_data = response.json()

    except requests.exceptions.RequestException as e:
        # Herhangi bir ağ hatası veya HTTP hatası olursa konsola yazdırıp boş liste döneriz.
        print(f"API isteği sırasında bir hata oluştu: {e}")
        return []

    # API'den gelen veriyi istenen formata dönüştürüyoruz.
    # List comprehension kullanarak daha kısa ve okunaklı bir kod yazıyoruz.
    formatted_pull_requests = [
        {
            "title": pr['title'],
            "num": pr['number'],
            "link": pr['html_url']
        }
        for pr in pull_requests_data
    ]
    
    return formatted_pull_requests