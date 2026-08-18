# -*- coding: utf-8 -*-
import json
from overrides import DISPLAY_NAMES

data = json.load(open("catalog_final.json", encoding="utf-8"))

def name_type_facets(p):
    facets = set()
    if any(l == "彫刻ボトル" for l in p["label_styles"]):
        facets.add("bottle")   # ボトルに名入れ
    if any(l != "彫刻ボトル" for l in p["label_styles"]):
        facets.add("label")    # ラベルに名入れ
    if any(a == "グラス・丸氷製氷カップ付き" for a in p["addons"]):
        facets.add("glass")    # グラス・酒器付き
    if "キーホルダー" in p["zakka_types"]:
        facets.add("keyholder")
    if not facets:
        # fallback: sake with no explicit label style is still a name-入れ bottle gift
        if p["category_src"] == "sake":
            facets.add("bottle")
        else:
            facets.add("other")
    return sorted(facets)

out = []
for p in data:
    name = DISPLAY_NAMES.get(p["id"])
    if not name:
        raise SystemExit(f"missing display name for {p['id']}: {p['rep_name']}")
    price_label = f"{p['price_min']:,}円" if p["price_min"] == p["price_max"] else f"{p['price_min']:,}〜{p['price_max']:,}円"
    out.append({
        "id": p["id"],
        "name": name,
        "url": p["rep_url"],
        "img": p["rep_image"],
        "src": p["category_src"],
        "priceLabel": price_label,
        "priceMin": p["price_min"],
        "volume": p["volume"],
        "variantCount": p["variant_count"],
        "sakeTypes": p["sake_types"],
        "zakkaTypes": p["zakka_types"],
        "labelStyles": p["label_styles"],
        "addons": p["addons"],
        "occasions": p["occasions"],
        "typeFacets": name_type_facets(p),
    })

with open("catalog_site.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))

print("wrote catalog_site.json with", len(out), "products")

# quick facet coverage report
from collections import Counter
c = Counter()
for p in out:
    for t in p["typeFacets"]:
        c[t]+=1
print("typeFacets coverage:", dict(c))
c2 = Counter()
for p in out:
    for t in p["sakeTypes"]:
        c2[t]+=1
print("sakeTypes coverage:", dict(c2))
c3 = Counter()
for p in out:
    for t in p["zakkaTypes"]:
        c3[t]+=1
print("zakkaTypes coverage:", dict(c3))
