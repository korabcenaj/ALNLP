import mwparserfromhell
import bz2
import re
import os

def extract_text_from_dump(dump_path, out_path):
    with bz2.open(dump_path, 'rt', encoding='utf-8') as f, open(out_path, 'w', encoding='utf-8') as out:
        page = []
        in_text = False
        for line in f:
            if '<text' in line:
                in_text = True
                page = []
            if in_text:
                page.append(line)
            if '</text>' in line and in_text:
                in_text = False
                text = ''.join(page)
                text = re.sub(r'<.*?>', '', text)  # Remove XML tags
                wikicode = mwparserfromhell.parse(text)
                plain = wikicode.strip_code()
                if len(plain.strip()) > 100:
                    out.write(plain.strip() + '\n')

def main():
    dump_path = '../data/sqwiki-latest-pages-articles.xml.bz2'  # Update with your path
    out_path = '../data/albanian_wikipedia.txt'
    extract_text_from_dump(dump_path, out_path)
    print(f"Wikipedia dump cleaned and saved to {out_path}")

if __name__ == '__main__':
    main()
