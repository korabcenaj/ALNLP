import os
import pandas as pd
import gzip
import json
from typing import Iterator

def read_oscar_gz(path: str) -> Iterator[str]:
    with gzip.open(path, 'rt', encoding='utf-8') as f:
        for line in f:
            try:
                obj = json.loads(line)
                if obj.get('lang') == 'sq':
                    yield obj['text']
            except Exception:
                continue

def save_texts(texts, out_path):
    with open(out_path, 'w', encoding='utf-8') as f:
        for t in texts:
            f.write(t.strip() + '\n')

def main():
    oscar_path = '../data/oscar-sq.jsonl.gz'  # Update with your path
    out_path = '../data/albanian_oscar.txt'
    texts = list(read_oscar_gz(oscar_path))
    save_texts(texts, out_path)
    print(f"Saved {len(texts)} Albanian texts to {out_path}")

if __name__ == '__main__':
    main()
