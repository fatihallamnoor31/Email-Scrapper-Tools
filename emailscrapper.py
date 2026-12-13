from collections import deque
import re
from bs4 import BeautifulSoup
import requests
import urllib.parse

print("====================================")
print("     EMAIL SCRAPER TOOL - KALI      ")
print("   BY JANCUK PRISTEL HACKER ALLAM   ")
print("====================================\n")

user_url = str(input('Enter the URL (e.g., https://example.com): '))
urls = deque([user_url])
scrapped_urls = set()
emails = set()
count = 0
limit = int(input('Enter the maximum number of pages to scrape : '))

try: 

    while len(urls):
        count += 1
        if count > limit: 
            break

        url = urls.popleft()
        scrapped_urls.add(url)
        parts = urllib.parse.urlsplit(url)
        base_url = f'{parts.scheme}://{parts.netloc}'
        path = url[:url.rfind('/') + 1] if '/' in parts.path else url
        
        print(f'[{count}] Memproses URL: {url}')

        try:
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            response = requests.get(url, headers=headers, timeout=10)
        except (requests.exceptions.MissingSchema, requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            continue

        new_emails = set(re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', response.text, re.I))
        emails.update(new_emails)

        soup = BeautifulSoup(response.text, 'html.parser')
        for anchor in soup.find_all('a'):
            link = anchor.attrs['href'] if 'href' in anchor.attrs else ''
            
            if link.startswith('/'):
                link = base_url + link
            elif not link.startswith('http'):
                link = path + link

            if link not in urls and link not in scrapped_urls:
                urls.append(link)

except KeyboardInterrupt:
    print('\n[!] Scrapping dihentikan oleh user (Ctrl+C).')

print('\n====================================')
print(f'Scrapping selesai. {len(emails)} email ditemukan:')
print('====================================')

for mail in emails:
    print(f' -> {mail}')
print('\n')