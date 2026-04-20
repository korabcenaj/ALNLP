import requests
from bs4 import BeautifulSoup
import re
import time
import os

def scrape_telegrafi(num_pages=5):
    base_url = 'https://telegrafi.com/lajme/page/'
    articles = []
    for i in range(1, num_pages+1):
        url = f'{base_url}{i}/'
        resp = requests.get(url)
        soup = BeautifulSoup(resp.text, 'lxml')
        for a in soup.select('a.article-link'):
            href = a.get('href')
            if href:
                art = requests.get(href)
                art_soup = BeautifulSoup(art.text, 'lxml')
                text = ' '.join([p.text for p in art_soup.select('div.article-content p')])
                if len(text) > 200:
                    articles.append(text)
                time.sleep(0.5)
    return articles

def scrape_shqiptarja(num_pages=5):
    base_url = 'https://shqiptarja.com/lajme?page='  # Example, update if needed
    articles = []
    for i in range(1, num_pages+1):
        url = f'{base_url}{i}'
        resp = requests.get(url)
        soup = BeautifulSoup(resp.text, 'lxml')
        for a in soup.select('a.news-title'):
            href = a.get('href')
            if href and href.startswith('http'):
                art = requests.get(href)
                art_soup = BeautifulSoup(art.text, 'lxml')
                text = ' '.join([p.text for p in art_soup.select('div.article-content p')])
                if len(text) > 200:
                    articles.append(text)
                time.sleep(0.5)
    return articles

def main():
    telegrafi = scrape_telegrafi()
    shqiptarja = scrape_shqiptarja()
    all_articles = telegrafi + shqiptarja
    out_path = '../data/news_articles.txt'
    with open(out_path, 'w', encoding='utf-8') as f:
        for art in all_articles:
            f.write(art.strip() + '\n')
    print(f"Saved {len(all_articles)} news articles to {out_path}")

if __name__ == '__main__':
    main()
