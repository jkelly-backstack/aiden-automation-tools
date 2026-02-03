#!/usr/bin/env python3
"""
Advanced Email Extractor - Premium Script
Extracts emails from multiple URLs in parallel with rate limiting.
"""

import asyncio
import aiohttp
import re
from typing import List

class AdvancedExtractor:
    def __init__(self, max_concurrent: int = 5):
        self.pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        self.semaphore = asyncio.Semaphore(max_concurrent)
    
    async def extract_from_url(self, session: aiohttp.ClientSession, url: str) -> dict:
        async with self.semaphore:
            try:
                async with session.get(url, timeout=10) as resp:
                    text = await resp.text()
                    emails = list(set(re.findall(self.pattern, text)))
                    return {'url': url, 'emails': emails, 'count': len(emails)}
            except Exception as e:
                return {'url': url, 'error': str(e), 'count': 0}
    
    async def extract_all(self, urls: List[str]) -> List[dict]:
        async with aiohttp.ClientSession() as session:
            tasks = [self.extract_from_url(session, url) for url in urls]
            return await asyncio.gather(*tasks)

if __name__ == "__main__":
    urls = ["https://example.com", "https://github.com"]
    extractor = AdvancedExtractor()
    results = asyncio.run(extractor.extract_all(urls))
    print(results)
