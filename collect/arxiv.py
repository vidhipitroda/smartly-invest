from typing import Optional

def arxiv_pdf_url(arxiv_id: str) -> Optional[str]:
    if not arxiv_id:
        return None
    # Normalize id like arXiv:xxxx.xxxx or xxxx.xxxx
    aid = arxiv_id.split(':')[-1]
    return f'https://arxiv.org/pdf/{aid}.pdf'
