"""Draws the buttons under the picture in README.md. Usage: python build/buttons.py (only when a button changes)"""
import os
from playwright.sync_api import sync_playwright
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "buttons")
os.makedirs(out, exist_ok=True)
B = {"oidc": "OIDC", "jml": "Joiner, Mover, Leaver", "pim": "PIM", "break-glass": "Break-Glass", "access-reviews": "Access Reviews"}
with sync_playwright() as p:
    g = p.chromium.launch().new_page(device_scale_factor=3)
    g.set_content("<style>@import url('https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@600&display=block');body{margin:0;background:transparent}b{display:inline-flex;align-items:center;height:40px;box-sizing:border-box;padding:0 18px;border-radius:20px;background:#101a16;border:1.5px solid #8ff0bd;color:#fff;font:600 16px 'Hanken Grotesk';white-space:nowrap}</style>" + "".join(f'<p><b id="{k}">{v}</b></p>' for k, v in B.items()), wait_until="networkidle")
    g.evaluate("document.fonts.ready")
    for k in B: g.locator(f'[id="{k}"]').screenshot(path=os.path.join(out, k + ".png"), omit_background=True)
