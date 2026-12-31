"""Audit exported tutorial HTML; requires beautifulsoup4."""
from collections import Counter, defaultdict
from pathlib import Path
from bs4 import BeautifulSoup

root = Path(__file__).resolve().parents[1] / 'out'
pages = sorted(root.glob('*/tutorials/*/index.html'))
if not pages:
    raise SystemExit('No exported tutorials found')
issues = Counter()
seen = defaultdict(list)
for page in pages:
    path = '/' + page.parent.relative_to(root).as_posix() + '/'
    soup = BeautifulSoup(page.read_bytes(), 'html.parser')
    for key, selector, attr in [('title','title',None), ('description','meta[name=description]','content'), ('canonical','link[rel=canonical]','href'), ('h1','h1',None)]:
        nodes = soup.select(selector)
        values = [(n.get(attr,'') if attr else n.get_text()).strip() for n in nodes]
        if len(values) != 1 or not values[0]:
            issues[key] += 1
            print(key, path, len(values))
        elif key == 'canonical' and values[0].rstrip('/') != ('https://1hour.guide'+path).rstrip('/'):
            issues['canonical mismatch'] += 1
            print('canonical mismatch', path, values[0])
        elif key in ('title','description'):
            seen[key, path.split('/')[1], values[0]].append(path)
for (key, lang, value), paths in seen.items():
    if len(paths) > 1:
        issues['duplicate '+key] += len(paths)
        print('duplicate', key, *paths)
print(len(pages), 'pages;', dict(issues))

import json
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

sitemap = ET.parse(root / 'sitemap.xml')
locations = {e.text for e in sitemap.iterfind('.//{*}loc')}
origin = 'https://1hour.guide'
for page in pages:
    path = '/' + page.parent.relative_to(root).as_posix() + '/'
    soup = BeautifulSoup(page.read_bytes(), 'html.parser')
    if origin + path not in locations:
        issues['not in sitemap'] += 1
        print('not in sitemap', path)
    expected = {lang: f'{origin}/{lang}/tutorials/{page.parent.name}/' for lang in ('en','zh') if (root/lang/'tutorials'/page.parent.name/'index.html').exists()}
    expected['x-default'] = expected.get('en', origin + path)
    if {n['hreflang']: n.get('href') for n in soup.select('link[hreflang]')} != expected:
        issues['alternate mismatch'] += 1
        print('alternate mismatch', path)
    blocks = soup.select('script[type="application/ld+json"]')
    if not blocks:
        issues['missing JSON-LD'] += 1
    for block in blocks:
        try:
            json.loads(block.get_text())
        except ValueError:
            issues['invalid JSON-LD'] += 1
            print('invalid JSON-LD', path)
for url in sorted(locations):
    target = root / urlparse(url).path.strip('/')
    if not target.is_file() and not (target/'index.html').exists():
        issues['missing sitemap target'] += 1
        print('missing sitemap target', url)
print(len(locations), 'sitemap URLs; total issues:', dict(issues))
