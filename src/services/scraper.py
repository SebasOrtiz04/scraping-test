from selenium.webdriver import Chrome
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
import re
from decimal import Decimal
import pandas as pd
import os
from datetime import datetime

class Scraper:

    DRIVER = None
    TIMEOUT = 3
    HEADLESS = True
    WINES = []
    
    def __init__(self, headless: bool = True):
        self.HEADLESS = headless

    def define_chrome_driver(self):
        chrome_driver_path = ChromeDriverManager().install()
        options = webdriver.ChromeOptions()
        options.add_argument(self.HEADLESS and '--headless' or '--window-size=1920,1080')
        self.DRIVER = Chrome(executable_path=chrome_driver_path, options=options)

    @staticmethod
    def parse_price(raw: str) -> float:
        if not raw:
            return 0.0
        m = re.search(r'[\d\.,-]+', raw)
        if not m:
            return 0.0
        token = m.group(0)
        token = token.split('-')[0].strip()              # si es rango, toma el primer valor
        digits = re.sub(r'\D', '', token)                # deja solo dígitos
        if not digits:
            return 0.0
        # si hay 2 o menos dígitos => son centavos
        if len(digits) <= 2:
            value = Decimal(digits) / Decimal('100')
        else:
            whole = digits[:-2]
            cents = digits[-2:]
            value = Decimal(whole) + (Decimal(cents) / Decimal('100'))
        return float(value)
    
    def get_liverpool_wines(self):
        wines_url = "https://www.liverpool.com.mx/tienda/N-%2FZhqgyRINub%2F5eaTvoZKFgYDaEKrAillyz4Yl%2BoPjR9Vl%2FReFxy5Srci5DQuw42e?s=vinos&st=sortPrice|1"

        try:
            # Navega a la URL
            print("Navegando a Liverpool...")
            self.DRIVER.get(wines_url)
            sleep(self.TIMEOUT)  # Más tiempo para que cargue completamente
            
            # Obtén el HTML para inspección
            print("\nBuscando estructura de productos...")
            
            productos = []
            
            # Si encontramos <ul>, obtiene todos los <li>
            productos_li = self.DRIVER.find_elements(By.XPATH, "//li[contains(@class,'m-product__card')]")
            print(f"Se encontraron {len(productos_li)} elementos <li>")

            for producto in productos_li:
                name = producto.find_element(By.XPATH, ".//h3[contains(@class,'card-title')]")
                brand = producto.find_element(By.XPATH, ".//h3[contains(@class,'a-card-brand')]")
                price = producto.find_element(By.XPATH, ".//p[contains(@class,'a-card-discount')]")

                item = {
                    'position': len(productos) + 1,
                    'name': name.text if name else '',
                    'brand': brand.text if brand else '',
                    'price': self.parse_price(price.text) if price else '',
                    'category': 'Vinos',
                    'subcategory': 'Tinto'
                }
                productos.append(item)
            self.WINES = productos

            return productos
            
        except Exception as e:
            print(f"Error en get_liverpool_wines: {e}")
            import traceback
            traceback.print_exc()
            return []
        
    def get_top_wines(self, limit: int = 5):
        return self.WINES[:limit]
    
    def get_top_wines_xlsx(self, limit: int = 5, filename: str = 'top_wines.xlsx'):
        
        wines = self.get_top_wines(limit=limit)
        df = pd.DataFrame(wines)

        headers = {
            'name': 'Nombre', 
            'brand': 'Marca', 
            'price': 'Precio',
            'category': 'Categoría',
            'subcategory': 'Subcategoría',
            'position': 'Posición'
        }

        df = df.rename(columns=headers)

        # Guardar con pandas directamente
        dirname = 'build'
        dirtime = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        full_dirname = os.path.join(dirname, dirtime)
        os.makedirs(full_dirname, exist_ok=True)
        full_filename = os.path.join(full_dirname, filename)
        df.to_excel(full_filename, index=False)

        os.startfile(full_filename)

        print(f"\nExcel guardado: {full_filename} (Total de productos: {len(wines)})")

    def end_session(self):
        self.DRIVER.quit()