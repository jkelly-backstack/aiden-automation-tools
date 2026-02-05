#!/usr/bin/env python3
"""
URL Metadata Fetcher - Extract rich metadata from any URL.
$5-10 product potential on Gumroad.

Fetches: title, description, Open Graph, Twitter cards, images, favicons.
"""

import re
import sys
import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


def get_domain(url):
    """Extract domain from URL for display."""
    parsed = urlparse(url)
    return parsed.netloc.replace('www.', '')


def fetch_metadata(url, delay=1):
    """Fetch all metadata from a URL."""
    import time
    time.sleep(delay)
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    metadata = {
        'url': url,
        'domain': get_domain(url),
        'status_code': response.status_code,
        'title': None,
        'description': None,
        'og_title': None,
        'og_description': None,
        'og_image': None,
        'og_type': None,
        'twitter_card': None,
        'twitter_site': None,
        'twitter_title': None,
        'twitter_description': None,
        'twitter_image': None,
        'favicon': None,
        'canonical_url': None,
        'author': None,
        'keywords': None,
        'language': None,
    }
    
    # Title
    title_tag = soup.find('title')
    if title_tag:
        metadata['title'] = title_tag.get_text().strip()
    
    # Meta description
    desc_tag = soup.find('meta', attrs={'name': 'description'})
    if desc_tag:
        metadata['description'] = desc_tag.get('content', '').strip()
    
    # Open Graph tags
    for tag in soup.find_all('meta', property=re.compile(r'^og:')):
        prop = tag.get('property', '')
        content = tag.get('content', '').strip()
        if prop == 'og:title':
            metadata['og_title'] = content
        elif prop == 'og:description':
            metadata['og_description'] = content
        elif prop == 'og:image':
            metadata['og_image'] = content
        elif prop == 'og:type':
            metadata['og_type'] = content
        elif prop == 'og:url':
            metadata['canonical_url'] = content
    
    # Twitter Card tags
    for tag in soup.find_all('meta', attrs={'name': re.compile(r'^twitter:')}):
        name = tag.get('name', '')
        content = tag.get('content', '').strip()
        if name == 'twitter:card':
            metadata['twitter_card'] = content
        elif name == 'twitter:site':
            metadata['twitter_site'] = content
        elif name == 'twitter:title':
            metadata['twitter_title'] = content
        elif name == 'twitter:description':
            metadata['twitter_description'] = content
        elif name == 'twitter:image':
            metadata['twitter_image'] = content
    
    # Other meta tags
    author_tag = soup.find('meta', attrs={'name': 'author'})
    if author_tag:
        metadata['author'] = author_tag.get('content', '').strip()
    
    keywords_tag = soup.find('meta', attrs={'name': 'keywords'})
    if keywords_tag:
        metadata['keywords'] = keywords_tag.get('content', '').strip()
    
    html_tag = soup.find('html')
    if html_tag:
        metadata['language'] = html_tag.get('lang', '').strip() or None
    
    # Favicon
    favicon_link = soup.find('link', rel=re.compile(r'icon|favicon'))
    if favicon_link:
        favicon_href = favicon_link.get('href', '')
        if favicon_href:
            if favicon_href.startswith('/'):
                parsed = urlparse(url)
                metadata['favicon'] = f"{parsed.scheme}://{parsed.netloc}{favicon_href}"
            elif favicon_href.startswith('http'):
                metadata['favicon'] = favicon_href
            else:
                parsed = urlparse(url)
                metadata['favicon'] = f"{parsed.scheme}://{parsed.netloc}/{favicon_href}"
    
    # Canonical URL
    canonical_link = soup.find('link', rel='canonical')
    if canonical_link and not metadata['canonical_url']:
        metadata['canonical_url'] = canonical_link.get('href', '').strip()
    
    return metadata


def format_metadata(metadata):
    """Format metadata for display."""
    lines = []
    lines.append(f"URL: {metadata['url']}")
    lines.append(f"Domain: {metadata['domain']}")
    lines.append(f"Status: {metadata['status_code']}")
    lines.append("")
    
    if metadata['title']:
        lines.append(f"Title: {metadata['title']}")
    
    if metadata['description']:
        lines.append(f"Description: {metadata['description']}")
    
    if metadata['og_title'] or metadata['og_description']:
        lines.append("")
        lines.append("Open Graph:")
        if metadata['og_title']:
            lines.append(f"  Title: {metadata['og_title']}")
        if metadata['og_description']:
            lines.append(f"  Description: {metadata['og_description']}")
        if metadata['og_image']:
            lines.append(f"  Image: {metadata['og_image']}")
        if metadata['og_type']:
            lines.append(f"  Type: {metadata['og_type']}")
    
    if metadata['twitter_card']:
        lines.append("")
        lines.append("Twitter Card:")
        lines.append(f"  Type: {metadata['twitter_card']}")
        if metadata['twitter_site']:
            lines.append(f"  Site: {metadata['twitter_site']}")
        if metadata['twitter_image']:
            lines.append(f"  Image: {metadata['twitter_image']}")
    
    if metadata['author']:
        lines.append("")
        lines.append(f"Author: {metadata['author']}")
    
    if metadata['keywords']:
        lines.append(f"Keywords: {metadata['keywords']}")
    
    if metadata['favicon']:
        lines.append(f"Favicon: {metadata['favicon']}")
    
    if metadata['canonical_url']:
        lines.append(f"Canonical: {metadata['canonical_url']}")
    
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python url_metadata_fetcher.py <url> [--json]")
        print("Example: python url_metadata_fetcher.py https://example.com")
        print("")
        print("Flags:")
        print("  --json    Output as JSON instead of formatted text")
        sys.exit(1)
    
    url = sys.argv[1]
    json_output = '--json' in sys.argv
    
    try:
        metadata = fetch_metadata(url)
        
        if json_output:
            print(json.dumps(metadata, indent=2))
        else:
            print(format_metadata(metadata))
            
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error parsing {url}: {e}")
        sys.exit(1)
