# -*- coding: utf-8 -*-
# Regenerates ../index.html from index_template.html + scripts/catalog_site.json.
# Run this after editing index_template.html or re-running build_catalog.py /
# build_site_json.py (e.g. after re-scraping the Rakuten category pages).
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

template = open(os.path.join(ROOT, "index_template.html"), encoding="utf-8").read()
catalog = open(os.path.join(ROOT, "scripts", "catalog_site.json"), encoding="utf-8").read()
out = template.replace("__CATALOG_JSON__", catalog)

out_path = os.path.join(ROOT, "index.html")
open(out_path, "w", encoding="utf-8").write(out)
print(f"wrote {out_path} ({len(out.encode('utf-8'))} bytes)")
