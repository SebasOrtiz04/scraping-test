from src.services import Scraper

def main():

    scraper = Scraper(headless=False)
    scraper.define_chrome_driver()
    scraper.get_liverpool_wines()
    scraper.end_session()
    scraper.get_top_wines_xlsx(filename='vinos_top.xlsx')

if __name__ == '__main__':
    main()