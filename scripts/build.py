"""Rebuild index.html from scripts/template.html and the data files. Run: python3 scripts/build.py"""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda *p: open(os.path.join(R, *p)).read()
URL = 'https://raw.githubusercontent.com/minhchien17/riftbound-pack-opener/main/prices.json'
out = (rd('scripts', 'template.html')
       .replace('__DATA__', rd('data', 'cards.json').replace('</', '<\\/'))
       .replace('__ASSETS__', rd('scripts', 'assets.json'))
       .replace('__PRICES__', rd('prices.json'))
       .replace("'__PRICE_URL__'", repr(URL)))
open(os.path.join(R, 'index.html'), 'w').write(out)
print('index.html rebuilt')
