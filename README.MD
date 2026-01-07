#  Scraping Challenge - Kimetrics 

Esta prueba técnica implementa un scraper en python utilizando `selenium` y `pandas` para extraer datos del sitio web de [Liverpool](https://www.liverpool.com.mx) y guardar los resultados en un archivo `.xlsx`.

## Requisitos

- Python 3.10+
- Chrome/Chromium instalado
- Paquetes: `selenium`, `webdriver-manager`, `pandas` (y `openpyxl` opcional para `.xlsx`)

## Instalación rápida

Windows (PowerShell):

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Estructura del proyecto

- `build/` — carpeta de salida para archivos generados
- `src/`
	- `main.py` — archivo principal
	- `services/scraper.py` — clase `Scraper`
- `requirements.txt`
- `README.md`

## Uso

Ejecutar desde la raíz del proyecto:

```powershell
python -m src.main
```

En `main.py` :

- **`Scraper(headless=False)`** : Crea una instancia de la Clase `Scraper` con la configuración `headless=False`.
- **`Scraper.define_chrome_driver()`**: Configura el driver de Chrome.
- **`Scraper.get_liverpool_wines()`**: Extrae los datos de el sitio web de [Liverpool](https://www.liverpool.com.mx), en este caso se esta haciendo el filtrado y ordenamiento desde los query params de la URL. Una vez extraidos los datos se extraen sanitizan y transforman.
- **`Scraper.get_top_wines_xlsx(filename='vinos_top.xlsx')`**: Se extraen los 5 primeros resultados y se guardan en un archivo `.xlsx` en la carpeta `build/` en una subcarpeta con la fecha y hora actual, posteriormente se abre el archivo en Excel.
- **`Scraper.end_session()`**: Cierra la sesión del navegador.

