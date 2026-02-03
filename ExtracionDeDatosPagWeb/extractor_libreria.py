import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

def probar_scraper_alternativo():
    # Usaremos la página de "Tendencias" o cualquier artículo de Wikipedia
    url = "https://es.wikipedia.org/wiki/Python"
    headers = {"User-Agent": "Mozilla/5.0"}

    print(f"🕵️ Intentando conexión alternativa a: {url}")

    try:
        respuesta = requests.get(url, headers=headers, timeout=10)
        
        if respuesta.status_code == 200:
            sopa = BeautifulSoup(respuesta.text, 'html.parser')
            
            # Extraemos los índices del contenido (li)
            items = sopa.find_all('li', class_='toclevel-1')
            
            lista_datos = []
            for i in items:
                texto = i.get_text().strip()
                lista_datos.append({"Seccion": texto})
                print(f"📌 Sección encontrada: {texto}")

            # --- GENERACIÓN DEL ARCHIVO ---
            df = pd.DataFrame(lista_datos)
            nombre_archivo = "datos_wikipedia.csv"
            df.to_csv(nombre_archivo, index=False, encoding='utf-8-sig')
            
            print(f"\n✅ ¡ÉXITO! Archivo '{nombre_archivo}' creado automáticamente.")
        else:
            print(f"⚠️ Error de servidor: {respuesta.status_code}")

    except Exception as e:
        print(f"❌ Sigue fallando la conexión: {e}")
        print("💡 TIP: Intenta cambiar la ubicación de tu VPN a 'Estados Unidos' o 'España'.")

if __name__ == "__main__":
    probar_scraper_alternativo()