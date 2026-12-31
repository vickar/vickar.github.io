"""Checks run before every deployment. Run locally: python3 scripts/check_site.py"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text(encoding="utf-8")
errors = []

# 1. Every local file the page points to must exist.
for ref in re.findall(r'(?:src|href)="([^"]+)"', html):
    if ref.startswith(("http:", "https:", "mailto:", "data:", "#")):
        continue
    if not (root / ref).is_file():
        errors.append(f"Missing file: {ref}")

# 2. Every in-page link (#work, #contact) must have a matching id.
ids = set(re.findall(r'\sid="([^"]+)"', html))
for anchor in re.findall(r'href="#([^"]+)"', html):
    if anchor not in ids:
        errors.append(f"Broken in-page link: #{anchor}")

# 3. Privacy guard: no phone numbers on a public site.
if re.search(r'href="tel:|\+(?:966|91)[\s-]?\d[\d\s-]{7,}', html):
    errors.append("Possible phone number found in index.html")

for e in errors:
    print(f"::error::{e}")
print("Site checks failed" if errors else "Site checks passed")
sys.exit(1 if errors else 0)
