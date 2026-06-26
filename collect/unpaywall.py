import requests
from typing import Optional

BASE = "https://api.unpaywall.org/v2/"
EMAIL = "your_email@example.com"  # Replace with your email per Unpaywall policy

def unpaywall_pdf(doi: str) -> Optional[str]:
    if not doi:
        return None
    url = BASE + doi
    params = {'email': EMAIL}
    resp = requests.get(url, params=params, timeout=20)
    if resp.status_code != 200:
        return None
    data = resp.json()
    best = data.get('best_oa_location')
    if best and best.get('url_for_pdf'):
        return best.get('url_for_pdf')
    return None
