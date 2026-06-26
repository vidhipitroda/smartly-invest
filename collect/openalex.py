import requests
from typing import List, Dict, Any

BASE = "https://api.openalex.org/works"

def search_openalex(query: str, per_page: int = 25, page: int = 1) -> List[Dict[str, Any]]:
    params = {
        'search': query,
        'per-page': per_page,
        'page': page,
    }
    resp = requests.get(BASE, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    results = []
    for item in data.get('results', []):
        doi = item.get('doi')
        arxiv_id = None
        # try to extract arXiv id from ids
        ids = item.get('ids', {})
        if ids:
            arxiv = ids.get('arxiv')
            if arxiv:
                arxiv_id = arxiv
        authors = ', '.join([a.get('display_name') for a in item.get('authorships', []) if a.get('display_name')])
        results.append({
            'id': item.get('id'),
            'title': item.get('title'),
            'authors': authors,
            'doi': doi,
            'arxiv_id': arxiv_id,
            'abstract': item.get('abstract_inverted_index') and ' '.join(item.get('abstract_inverted_index', {}).keys()) or item.get('abstract'),
            'year': item.get('publication_year'),
            'pdf_url': None,
            'source': 'openalex',
            'raw_json': str(item),
        })
    return results
