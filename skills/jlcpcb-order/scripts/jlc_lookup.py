#!/usr/bin/env python3
"""Look up parts in the JLCPCB assembly parts library.

This calls the search endpoint that the JLCPCB web site itself uses. It is not a documented API and may
change or stop working without notice. Keep the request rate low.

Usage:
  jlc_lookup.py C8598 C95872            # look up by JLCPCB part number
  jlc_lookup.py -k "22uF 0805 X5R"      # keyword search, basic parts first
"""
import json
import sys
import urllib.request

URL = "https://jlcpcb.com/api/overseas-pcb-order/v1/shoppingCart/smtGood/selectSmtComponentList"


def search(keyword, size=10, basic_only=False):
    body = {"keyword": keyword, "currentPage": 1, "pageSize": size}
    if basic_only:
        body["componentLibraryType"] = "base"
    req = urllib.request.Request(
        URL, data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.load(r)
    return ((d.get("data") or {}).get("componentPageInfo") or {}).get("list") or []


def price(c):
    p = c.get("componentPrices") or []
    return p[0].get("productPrice") if p else None


def show(c):
    print(f"{c['componentCode']:<10} {c.get('componentLibraryType', ''):<7} "
          f"stock={c.get('stockCount'):<8} ${price(c)}  {c.get('componentModelEn')} "
          f"[{c.get('componentSpecificationEn')}] {c.get('describe', '')[:90]}")


def main(argv):
    if argv and argv[0] == "-k":
        basic = "--basic" in argv
        for kw in [a for a in argv[1:] if a != "--basic"]:
            print(f"## {kw}")
            for c in search(kw, 8, basic):
                show(c)
        return
    for code in argv:
        hits = [c for c in search(code, 5) if c["componentCode"] == code]
        if hits:
            show(hits[0])
        else:
            print(f"{code:<10} NOT FOUND")


if __name__ == "__main__":
    main(sys.argv[1:])
