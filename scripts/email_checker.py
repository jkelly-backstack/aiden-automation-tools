#!/usr/bin/env python3
"""Simple email checker for common patterns."""

import re
from pathlib import Path

def find_emails_in_file(filepath: str) -> list:
    """Find email addresses in a file."""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    with open(filepath, 'r') as f:
        content = f.read()
    
    return list(set(re.findall(pattern, content)))

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python email_checker.py <file>")
    else:
        emails = find_emails_in_file(sys.argv[1])
        for email in emails:
            print(email)
