import argparse
import time
import os
import requests
from tqdm import tqdm
from . import openalex, unpaywall, arxiv, db


def download_pdf(url: str, dest_folder: str, timeout: int = 30) -> str:
    os.makedirs(dest_folder, exist_ok=True)
    local = os.path.join(dest_folder, url.split('/')[-1].split('?')[0])
    try:
        resp = requests.get(url, stream=True, timeout=timeout)
        resp.raise_for_status()
        with open(local, 'wb') as f:
            for chunk in resp.iter_content(1024 * 8):
                if chunk:
                    f.write(chunk)
        return local
    except Exception as e:
        print(f"Failed to download {url}: {e}")
        return ''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--query', required=True)
    parser.add_argument('--max', type=int, default=20)
    parser.add_argument('--download', action='store_true')
    args = parser.parse_args()

    conn = db.init_db()

    per_page = 25
    page = 1
    collected = 0
    while collected < args.max:
        results = openalex.search_openalex(args.query, per_page=per_page, page=page)
        if not results:
            break
        for item in results:
            if collected >= args.max:
                break
            # resolve pdf
            pdf = None
            if item.get('arxiv_id'):
                pdf = arxiv.arxiv_pdf_url(item.get('arxiv_id'))
            if not pdf and item.get('doi'):
                pdf = unpaywall.unpaywall_pdf(item.get('doi'))
            item['pdf_url'] = pdf
            db.upsert_work(conn, item)
            collected += 1
            time.sleep(0.5)
        page += 1

    print(f'Collected {collected} works into database.')

    if args.download:
        cur = conn.cursor()
        cur.execute('SELECT id, title, pdf_url FROM works WHERE pdf_url IS NOT NULL')
        rows = cur.fetchall()
        for _id, title, pdf_url in tqdm(rows[:args.max], desc='Downloading PDFs'):
            if not pdf_url:
                continue
            download_pdf(pdf_url, dest_folder='pdfs')


if __name__ == '__main__':
    main()
