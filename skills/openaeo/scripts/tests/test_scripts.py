"""Fixture checks for the two scripts. Run: python3 -I tests/test_scripts.py"""
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import site_check as sc  # noqa: E402

# 5. crawl order: key pages first, boilerplate last, one per section in turn
urls = ["https://x.io/terms", "https://x.io/privacy", "https://x.io/legal/dpa", "https://x.io/careers",
        "https://x.io/our-team", "https://x.io/cart", "https://x.io/security", "https://x.io/cookies",
        "https://x.io/pages/wholesale-terms", "https://x.io/blogs/news/a-long-post", "https://x.io/blogs/b",
        "https://x.io/collections/gifts", "https://x.io/products/jar", "https://x.io/x-vs-y", "https://x.io/pages/about",
        "https://x.io/recipes/biscuits", "https://x.io/changelog"]
order = sc.crawl_order(urls)
print("crawl order:", [u.removeprefix("https://x.io") for u in order])
assert order.index("https://x.io/products/jar") < order.index("https://x.io/terms")
assert all(order.index(k) < 9 for k in ["https://x.io/products/jar", "https://x.io/blogs/b", "https://x.io/collections/gifts",
                                        "https://x.io/x-vs-y", "https://x.io/recipes/biscuits"])
assert set(order[-8:]) == {u for u in urls if sc.BOILERPLATE.search(u.removeprefix("https://x.io"))}

# 6. key paths and subdomains
robots = "User-agent: *\nDisallow: /collections\n\nUser-agent: GPTBot\nDisallow: /\n"
b = sc.check_robots(sc.robots_rules(robots), ["/", "/products/", "/collections/", "/blogs/"])
print("blocked:", {k: v for k, v in b.items() if v})
assert b["OAI-SearchBot"] == ["/collections/"] and b["GPTBot"] == ["/", "/products/", "/collections/", "/blogs/"]
probs = sc.robots_problems("The site's", b)
assert any("Googlebot" in p and "/collections/" in p for p in probs) and not any(p.startswith("The site's robots.txt blocks GPTBot") for p in probs)
assert any("Google-Extended" in p and "Gemini" in p for p in probs)
hosts = sc.related_hosts("www.x.io", ["https://shop.x.io/a", "https://blog.x.io/", "https://shop.other.io/", "https://app.x.io/"])
print("subdomains:", hosts)
assert hosts == ["blog.x.io", "shop.x.io"]
assert sc.detect_platform('<script src="https://cdn.shopify.com/s/files/x.js"></script>') == "shopify"
assert sc.PRODUCT_PATH.search("/products/raw-honey") and not sc.PRODUCT_PATH.search("/collections/all")

# 7. new user agents
for t in ["Googlebot", "Bingbot", "ChatGPT-User", "Claude-User", "Perplexity-User", "Meta-ExternalAgent",
          "Amazonbot", "DuckAssistBot", "MistralAI-User"]:
    assert t in sc.ROBOTS_TOKENS and t in sc.CRAWLER_UAS, t

# 4. relative canonical resolved before comparing (served locally)
os.chdir(os.path.join(HERE, "fixture", "site"))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Quiet)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_address[1]}"
rows, problems, _ = sc.crawl([base + "/products/sample-jar/"], 1)
print("crawl problems:", problems)
assert rows[0]["canonical"] == "/products/sample-jar" and not problems
_, _, html, _ = sc.fetch(base + "/products/sample-jar/")
info = sc.product_checks(html)
print("product checks:", {k: info[k] for k in ("offer_price", "availability", "brand", "identifiers")}, info["notes"])
assert info["product_schema"] and info["offer_price"] == "18.00" and info["brand"] == "Hollow Creek Honey"
assert info["availability"] == "SoldOut" and info["identifiers"] == ["sku"] and not info["problems"]
assert any("seasonal" in n for n in info["notes"]) and any("shippingDetails" in n for n in info["notes"])
assert sc.product_checks("<html><body>no schema here</body></html>")["problems"]
srv.shutdown()
print("site_check fixture checks passed")

SCRIPTS = os.path.dirname(HERE)
AEO = os.path.join(HERE, "fixture", "audit")


def run(*args):
    return subprocess.run([sys.executable, "-I", *args], capture_output=True, text=True, check=True)


# score_answers.py: 1 (scheme + subdomains), 3 (not_confused_with, citation labels), 2 (recommended matching)
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, "results.json")
    run(os.path.join(SCRIPTS, "score_answers.py"), AEO, "--out", out)
    d = json.load(open(out))
    rows = {r["id"]: r for r in d["answers"]}
    assert rows["p01"]["own_site_cited"] and rows["b01"]["own_site_cited"]
    assert d["summary"]["top_cited_third_party_domains"] == [["g2.com", 2]], d["summary"]["top_cited_third_party_domains"]
    assert rows["p02"]["named_in_order"] == ["Gatehouse"]  # "[docs.keystone.io/sso]" is a citation, "Lumen ... telecom" is the other Lumen
    assert len(rows["p01"]["mentions_skipped_as_other_product"]) == 1 and rows["p01"]["brand_named"]
    rows["p01"]["recommended"] = ["keystone auth", "lumen", "GATEHOUSE"]
    rows["p02"]["recommended"] = ["gatehouse.co.uk", "Okta"]
    json.dump(d, open(out, "w"))
    res = run(os.path.join(SCRIPTS, "score_answers.py"), AEO, "--out", out)
    d = json.load(open(out))
    s = d["summary"]
    assert s["brand_recommended"] == "1/2" and s["share_of_voice"]["Gatehouse"] == "40.0%", s
    assert s["recommended_names_matching_no_tracked_brand"] == {"Okta": 1} and "WARNING" in res.stdout
    assert [r["recommended"] for r in d["answers"] if r["id"] == "p01"] == [["keystone auth", "lumen", "GATEHOUSE"]]
print("score_answers fixture checks passed")

# score_answers.py: retailers and product cards
with tempfile.TemporaryDirectory() as tmp:
    aeo = os.path.join(tmp, "aeo")
    os.makedirs(os.path.join(aeo, "answers", "chatgpt"))
    json.dump({"brand": "Hollow Creek Honey", "aliases": ["Hollow Creek"], "domain": "hollowcreekhoney.com",
               "competitors": {"Goldleaf Apiaries": "goldleafapiaries.com"},
               "retailers": {"Amazon": "amazon.com"}}, open(os.path.join(aeo, "brand.json"), "w"))
    open(os.path.join(aeo, "prompts.md"), "w").write(
        "| id | prompt | type | words |\n|---|---|---|---|\n| p01 | best raw honey to order online | best | category |\n")
    open(os.path.join(aeo, "answers", "chatgpt", "p01.md"), "w").write(
        "Goldleaf Apiaries is a good pick, or grab a jar on Amazon.\n\n## Sources\n- https://example.com/best-honey\n\n"
        "## Product cards\n- Raw Sourwood Honey | Hollow Creek Honey | $18.00\n- Clover Honey 2 lb | Amazon | $14.99\n")
    run(os.path.join(SCRIPTS, "score_answers.py"), aeo)
    d = json.load(open(os.path.join(aeo, "results.json")))
    r = d["answers"][0]
    assert r["named_in_order"] == ["Goldleaf Apiaries", "Amazon"], r["named_in_order"]  # cards don't count as prose
    assert not r["brand_named"] and r["brand_in_product_cards"] and r["product_card_brands"] == ["Hollow Creek Honey", "Amazon"]
    assert d["summary"]["tracked"]["Amazon"] == "retailer" and d["summary"]["brand_in_product_cards"] == "1/1"
    assert d["summary"]["top_cited_third_party_domains"] == [["example.com", 1]]
print("e-commerce scoring checks passed")
