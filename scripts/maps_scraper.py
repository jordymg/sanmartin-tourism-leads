#!/usr/bin/env python3
"""
Google Maps Scraper para cabañas turísticas
Extrae información de alojamientos en San Martín de los Andes
"""

import csv
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Configuración
SEARCH_QUERY = "cabañas en San Martín de los Andes"
OUTPUT_FILE = "../data/cabins_dataset.csv"
MAX_RESULTS = 100
SCROLL_PAUSE_TIME = 2


class GoogleMapsScraper:
    """Scraper para extraer información de Google Maps"""

    def __init__(self):
        """Inicializar el navegador"""
        options = webdriver.ChromeOptions()
        options.add_argument('--headless')  # Ejecutar en segundo plano
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--lang=es')

        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)
        self.results = []

    def search(self, query):
        """Realizar búsqueda en Google Maps"""
        print(f"🔍 Buscando: {query}")

        # Construir URL de búsqueda
        search_url = f"https://www.google.com/maps/search/{query.replace(' ', '+')}"
        self.driver.get(search_url)

        # Esperar a que carguen los resultados
        time.sleep(3)

    def scroll_results(self):
        """Hacer scroll en el panel de resultados para cargar más elementos"""
        print("📜 Cargando resultados...")

        try:
            # Encontrar el panel de resultados
            scrollable_div = self.driver.find_element(
                By.CSS_SELECTOR,
                "div[role='feed']"
            )

            last_height = 0
            while len(self.results) < MAX_RESULTS:
                # Scroll hacia abajo
                self.driver.execute_script(
                    'arguments[0].scrollTop = arguments[0].scrollHeight',
                    scrollable_div
                )
                time.sleep(SCROLL_PAUSE_TIME)

                # Verificar si llegamos al final
                new_height = self.driver.execute_script(
                    'return arguments[0].scrollHeight',
                    scrollable_div
                )

                if new_height == last_height:
                    break

                last_height = new_height

                # Contar resultados actuales
                elements = self.driver.find_elements(
                    By.CSS_SELECTOR,
                    "a[href^='https://www.google.com/maps/place']"
                )
                print(f"   Encontrados: {len(elements)} resultados")

        except Exception as e:
            print(f"⚠️  Error en scroll: {e}")

    def extract_business_data(self):
        """Extraer datos de cada negocio"""
        print("📊 Extrayendo datos de negocios...")

        # Obtener todos los enlaces de negocios
        business_links = self.driver.find_elements(
            By.CSS_SELECTOR,
            "a[href^='https://www.google.com/maps/place']"
        )

        print(f"   Total de negocios encontrados: {len(business_links)}")

        for idx, link in enumerate(business_links[:MAX_RESULTS], 1):
            try:
                # Click en el negocio
                self.driver.execute_script("arguments[0].click();", link)
                time.sleep(2)

                # Extraer información
                data = self._extract_details()

                if data:
                    self.results.append(data)
                    print(f"   ✅ {idx}. {data['nombre']}")

            except Exception as e:
                print(f"   ❌ Error en negocio {idx}: {e}")
                continue

    def _extract_details(self):
        """Extraer detalles de un negocio específico"""
        try:
            data = {
                'nombre': '',
                'telefono': '',
                'email': '',
                'web': '',
                'direccion': '',
                'google_maps_link': '',
                'rating': '',
                'reviews': '',
                'fecha_extraccion': datetime.now().strftime('%Y-%m-%d')
            }

            # Nombre
            try:
                nombre_elem = self.driver.find_element(By.CSS_SELECTOR, "h1")
                data['nombre'] = nombre_elem.text
            except NoSuchElementException:
                pass

            # Teléfono
            try:
                telefono_elem = self.driver.find_element(
                    By.CSS_SELECTOR,
                    "button[data-item-id^='phone:tel:']"
                )
                data['telefono'] = telefono_elem.get_attribute('data-item-id').replace('phone:tel:', '')
            except NoSuchElementException:
                pass

            # Sitio web
            try:
                web_elem = self.driver.find_element(
                    By.CSS_SELECTOR,
                    "a[data-item-id='authority']"
                )
                data['web'] = web_elem.get_attribute('href')
            except NoSuchElementException:
                pass

            # Dirección
            try:
                direccion_elem = self.driver.find_element(
                    By.CSS_SELECTOR,
                    "button[data-item-id='address']"
                )
                data['direccion'] = direccion_elem.get_attribute('aria-label').replace('Dirección: ', '')
            except NoSuchElementException:
                pass

            # Link de Google Maps
            data['google_maps_link'] = self.driver.current_url

            # Rating
            try:
                rating_elem = self.driver.find_element(
                    By.CSS_SELECTOR,
                    "span[role='img'][aria-label*='estrellas']"
                )
                data['rating'] = rating_elem.get_attribute('aria-label').split()[0]
            except NoSuchElementException:
                pass

            return data

        except Exception as e:
            print(f"      Error extrayendo detalles: {e}")
            return None

    def save_to_csv(self):
        """Guardar resultados en CSV"""
        if not self.results:
            print("⚠️  No hay datos para guardar")
            return

        print(f"\n💾 Guardando {len(self.results)} resultados en {OUTPUT_FILE}")

        fieldnames = [
            'nombre', 'telefono', 'email', 'web', 'direccion',
            'google_maps_link', 'rating', 'reviews', 'fecha_extraccion'
        ]

        with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.results)

        print("✅ Datos guardados exitosamente")

    def close(self):
        """Cerrar el navegador"""
        self.driver.quit()


def main():
    """Función principal"""
    print("=" * 60)
    print("🗺️  Google Maps Scraper - Cabañas San Martín de los Andes")
    print("=" * 60)
    print()

    scraper = GoogleMapsScraper()

    try:
        # Realizar búsqueda
        scraper.search(SEARCH_QUERY)

        # Cargar más resultados
        scraper.scroll_results()

        # Extraer datos
        scraper.extract_business_data()

        # Guardar en CSV
        scraper.save_to_csv()

        print()
        print("=" * 60)
        print(f"✅ Proceso completado: {len(scraper.results)} cabañas extraídas")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ Error general: {e}")

    finally:
        scraper.close()


if __name__ == "__main__":
    main()
