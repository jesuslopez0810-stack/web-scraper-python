import requests
from bs4 import BeautifulSoup

def ejecutar_scraper(url):
    try:
        # 1. Hacemos la petición a la web
        print(f"🌐 Accediendo a: {url}")
        respuesta = requests.get(url)
        
        # 2. Convertimos el código HTML en algo que Python entienda
        sopa = BeautifulSoup(respuesta.text, 'html.parser')
        
        # 3. Extraemos información básica
        titulo_web = sopa.title.string
        print(f"✅ Título de la página: {titulo_web}")
        
        # 4. Buscamos todos los encabezados (h1)
        encabezados = sopa.find_all('h1')
        for h1 in encabezados:
            print(f"📌 Encabezado encontrado: {h1.text.strip()}")

    except Exception as e:
        print(f"❌ Error al conectar: {e}")

if __name__ == "__main__":
    # Usaremos una web de ejemplo segura para practicar
    url_prueba = "https://example.com"
    ejecutar_scraper(url_prueba)