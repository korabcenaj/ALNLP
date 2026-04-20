import os
import re
import unicodedata

def normalize_text(text):
    text = unicodedata.normalize('NFKC', text)
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text

def deduplicate_file(in_path, out_path):
    seen = set()
    with open(in_path, 'r', encoding='utf-8') as fin, open(out_path, 'w', encoding='utf-8') as fout:
        for line in fin:
            norm = normalize_text(line)
            if norm and norm not in seen:
                fout.write(norm + '\n')
                seen.add(norm)

def main():
    sources = ['../data/albanian_oscar.txt', '../data/albanian_wikipedia.txt', '../data/news_articles.txt']
    out_path = '../data/albanian_corpus_dedup.txt'
    all_lines = []
    for src in sources:
        if os.path.exists(src):
            with open(src, 'r', encoding='utf-8') as f:
                all_lines.extend(f.readlines())
    with open('tmp_all.txt', 'w', encoding='utf-8') as tmp:
        tmp.writelines(all_lines)
    deduplicate_file('tmp_all.txt', out_path)
    os.remove('tmp_all.txt')
    print(f"Deduplicated and normalized corpus saved to {out_path}")

if __name__ == '__main__':
    main()
