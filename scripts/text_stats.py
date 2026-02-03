#!/usr/bin/env python3
"""Simple text statistics."""

import sys
from collections import Counter

def stats_from_file(filepath: str) -> dict:
    """Calculate basic text stats."""
    with open(filepath, 'r') as f:
        text = f.read()
    
    words = text.split()
    return {
        'lines': len(text.split('\n')),
        'words': len(words),
        'chars': len(text),
        'unique_words': len(set(w.lower() for w in words)),
        'top_words': Counter(words).most_common(5)
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python text_stats.py <file>")
    else:
        stats = stats_from_file(sys.argv[1])
        for k, v in stats.items():
            print(f"{k}: {v}")
