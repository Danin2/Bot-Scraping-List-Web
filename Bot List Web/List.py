import time
import os
import csv
from urllib.parse import urlparse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException, TimeoutException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- KONFIGURASI ---
DATA_FILENAME = 'data.txt'
OUTPUT_CSV = 'result.csv'
MAX_PAGES_TO_SEARCH = 10
# -------------------

def normalize_url(url):
    if not url:
        return ""
    try:
        parsed_url = urlparse(url)
        domain = parsed_url.netloc
        if domain.startswith('www.'):
            domain = domain[4:]
        return domain.lower()
    except Exception:
        return ""

def load_data_from_txt(filename):
    data_list = []
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' tidak ditemukan.")
        return None

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or ',' not in line:
                continue
            query, target_url = line.split(',', 1)
            data_list.append({
                'query': query.strip(),
                'target_url': target_url.strip()
            })

    return data_list if data_list else None

def handle_captcha(driver):
    if "unusual traffic" in driver.title.lower() or "captcha" in driver.current_url.lower():
        print("\n[!] CAPTCHA terdeteksi. Silakan selesaikan manual...")
        while "unusual traffic" in driver.title.lower() or "captcha" in driver.current_url.lower():
            time.sleep(3)
        print("[✓] CAPTCHA selesai.\n")

def find_and_report(driver, query, target_url):
    print(f"--- Mencari: '{query}' ---")
    target_url_normalized = normalize_url(target_url)

    for page in range(1, MAX_PAGES_TO_SEARCH + 1):
        start = (page - 1) * 10
        url = f"https://www.google.com/search?q={query}&start={start}"

        try:
            driver.get(url)
            handle_captcha(driver)

            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "h3"))
            )

            headings = driver.find_elements(By.CSS_SELECTOR, "h3")

            for heading in headings:
                try:
                    link = heading.find_element(By.XPATH, "./ancestor::a").get_attribute("href")
                    if link and normalize_url(link) == target_url_normalized:
                        print(f"✅ Ditemukan di Page {page}")
                        return f"Page {page}"
                except NoSuchElementException:
                    continue

            time.sleep(2)

        except TimeoutException:
            print(f"[!] Page {page} timeout")
            continue

    print("❌ Tidak ditemukan")
    return "Not Found"

def write_csv_header():
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerow(["Query", "Result"])

def append_to_csv(query, result):
    with open(OUTPUT_CSV, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerow([query, result])

def main():
    data_list = load_data_from_txt(DATA_FILENAME)
    if not data_list:
        print("Tidak ada data untuk diproses.")
        return

    write_csv_header()

    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--log-level=3")

    driver = webdriver.Chrome(options=chrome_options)
    print(f"Bot berjalan. Total data: {len(data_list)}\n")

    try:
        for item in data_list:
            query = item['query']
            target_url = item['target_url']

            result = find_and_report(driver, query, target_url)
            append_to_csv(query, result)

            print("-" * 40)
            time.sleep(3)

    finally:
        input("\nSelesai. Tekan Enter untuk menutup browser...")
        driver.quit()
        print("Browser ditutup.")

if __name__ == "__main__":
    main()