# -*- coding: utf-8 -*-
import json, re
from collections import defaultdict, OrderedDict

data = json.load(open("catalog_raw.json", encoding="utf-8"))

def seg_of(url):
    return url.rstrip("/").split("/")[-1]

# ---- exclude off-theme zakka items (furniture / bulk openers / non-personalizable mascot / refill-only) ----
EXCLUDE_CODES = {
    "2190010001024", "2190010001031", "2190010001048", "2190010001055", "2190010001062",  # camp furniture, no name-入れ
    "2199070000022-10", "2199070000022-30",  # bulk bottle-opener packs, not a personalized gift
    "2190010000393",  # mascot keyholder, no personalization mentioned
    "2190010000140",  # pen refill only, not a standalone gift
}
data = [d for d in data if seg_of(d["url"]) not in EXCLUDE_CODES]

def base_code(url):
    seg = seg_of(url)
    m = re.match(r'^(\d{8,14})', seg)
    return m.group(1) if m else seg

groups = OrderedDict()
for item in data:
    key = base_code(item["url"])
    groups.setdefault(key, []).append(item)

# ---------- keyword dictionaries (derive only from title text, never invent) ----------
SAKE_TYPE_RULES = [
    ("ウイスキー", ["ウイスキー","ウィスキー","ホワイトホース","フォアローゼズ","ジョニーウォーカー","シーバスリーガル",
                  "オールドクロウ","富士山麓","陸","サントリー オールド","サントリーオールド","角瓶","スーパーニッカ",
                  "ブラックニッカ","デュワーズ","ジムビーム","富嶽三十六景"]),
    ("焼酎", ["焼酎","霧島","芋焼酎","麦焼酎"]),
    ("日本酒", ["日本酒","純米","大吟醸","本醸造"]),
    ("ワイン", ["ワイン","ルミエール"]),
    ("ビール", ["ビール","クラフトビール"]),
    ("シャンパン・スパークリング", ["シャンパン","スパークリング"]),
    ("リキュール・スピリッツ", ["リキュール","梅酒","スピリッツ","ジン","ウォッカ","ボンベイサファイア"]),
]

LABEL_STYLE_RULES = [
    ("表彰状・感謝状ラベル", ["表彰状","感謝状"]),
    ("指名手配(WANTED)ラベル", ["指名手配","WANTED","ウォンテッド"]),
    ("写真入りラベル", ["写真入り","写真で作れる","写真ラベル","写真と名前"]),
    ("キラキラホログラムラベル", ["キラキラ","ホログラム"]),
    ("だるま柄ラベル", ["だるま","色だるま"]),
    ("彫刻ボトル", ["彫刻ボトル","彫刻"]),
    ("本物そっくりラベル", ["本物そっくり"]),
    ("ハート型ラベル", ["ハート型"]),
    ("和柄ラベル", ["和風","和柄","亀甲"]),
]

ADDON_RULES = [
    ("グラス・丸氷製氷カップ付き", ["グラス・丸氷製氷カップ","グラス付き"]),
    ("選べるおつまみ2種付き", ["おつまみ2種","おつまみ付き"]),
    ("スキットル(携帯ボトル)付き", ["スキットル"]),
]

ZAKKA_TYPE_RULES = [
    ("キーホルダー", ["キーホルダー"]),
    ("文具・ステーショナリー", ["ボールペン","替芯"]),
    ("グラス・タンブラー・マグ", ["タンブラー","マグカップ","グラス"]),
    ("インテリア雑貨(ペーパーウェイト・コースター)", ["ペーパーウェイト","コースター"]),
    ("バス・ボディギフト", ["入浴剤","バスタブ"]),
    ("アウトドア・携帯ボトル", ["スキットル","ヒップフラスコ","フラスコ"]),
    ("ヘアケア", ["パドルブラシ","ヘアブラシ"]),
    ("フォトギフト", ["キャンバス","写真入りプレゼント"]),
]

OCCASION_RULES = [
    ("誕生日", ["誕生日"]),
    ("還暦祝い", ["還暦"]),
    ("古希祝い", ["古希"]),
    ("退職祝い", ["退職祝い"]),
    ("開店・昇進祝い", ["開店祝い","昇進祝い","開店"]),
    ("結婚祝い", ["結婚祝い"]),
    ("父の日", ["父の日"]),
    ("母の日", ["母の日"]),
    ("成人祝い", ["成人祝い","20歳"]),
    ("新築祝い", ["新築祝い"]),
    ("記念日", ["記念日","記念品"]),
    ("バレンタイン・ホワイトデー", ["バレンタイン","ホワイトデー"]),
    ("出産・内祝い", ["出産祝い","内祝い"]),
    ("敬老の日", ["敬老"]),
]

def match_rules(text, rules):
    hits = []
    for label, keywords in rules:
        if any(kw in text for kw in keywords):
            hits.append(label)
    return hits

def extract_volume(text):
    m = re.search(r'(\d{2,4})\s*ml', text, re.IGNORECASE)
    return f"{m.group(1)}ml" if m else None

def price_to_int(price_str):
    m = re.search(r'([\d,]+)', price_str)
    return int(m.group(1).replace(",", "")) if m else None

def clean_brand_name(names):
    # find the longest common leading fragment isn't reliable; instead pick the shortest, cleanest title as base label
    shortest = min(names, key=len)
    return shortest

products = []
for key, items in groups.items():
    all_text = " / ".join(it["name"] for it in items)
    src = items[0]["category_src"]

    sake_types = match_rules(all_text, SAKE_TYPE_RULES) if src == "sake" else []
    if src == "sake" and not sake_types:
        sake_types = ["その他の酒"]
    zakka_types = match_rules(all_text, ZAKKA_TYPE_RULES) if src == "zakka" else []
    if src == "zakka" and not zakka_types:
        zakka_types = ["その他の名入れ雑貨"]
    label_styles = match_rules(all_text, LABEL_STYLE_RULES)
    addons = match_rules(all_text, ADDON_RULES)
    occasions = match_rules(all_text, OCCASION_RULES)
    volume = extract_volume(all_text)

    prices = [price_to_int(it["price"]) for it in items if price_to_int(it["price"])]
    price_min, price_max = (min(prices), max(prices)) if prices else (None, None)

    # representative = variant with shortest name (usually the plain / clearest one), prefer non-"+addon" variant if possible
    plain_candidates = [it for it in items if not any(a_kw in it["name"] for _, kws in ADDON_RULES for a_kw in kws)]
    rep_pool = plain_candidates if plain_candidates else items
    rep = min(rep_pool, key=lambda it: len(it["name"]))

    products.append({
        "id": key,
        "category_src": src,  # "sake" or "zakka"
        "rep_name": rep["name"],
        "rep_url": rep["url"],
        "rep_image": rep["image"].split("?")[0] + "?fitin=700:700",
        "variant_count": len(items),
        "price_min": price_min,
        "price_max": price_max,
        "sake_types": sake_types,
        "zakka_types": zakka_types,
        "volume": volume,
        "label_styles": label_styles,
        "addons": addons,
        "occasions": occasions,
        "all_names": [it["name"] for it in items],
        "all_urls": [it["url"] for it in items],
    })

print("Final product count:", len(products))
print("  sake:", sum(1 for p in products if p["category_src"]=="sake"))
print("  zakka:", sum(1 for p in products if p["category_src"]=="zakka"))

with open("catalog_final.json", "w", encoding="utf-8") as f:
    json.dump(products, f, ensure_ascii=False, indent=1)
