#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One name, address and phone across the site (Google matches these against the Business Profile).
Idempotent: run after any generator. Business Profile: maps.google.com/?cid=8292788936360435908"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHONE, TEL = "0477 956 268", "+61477956268"
STREET, ADDRESS = "Suite 101/11 Chandos Street", "Suite 101/11 Chandos Street, St Leonards NSW 2065"
GBP = "https://maps.google.com/?cid=8292788936360435908"
FOOTER_NAP = (f'<p data-noi18n="true" data-nap="true" class="text-on-primary/80 text-sm text-center">'
              f'<a class="hover:underline" href="tel:{TEL}">{PHONE}</a> · {ADDRESS}</p>')
CALL_ROW = ('<div class="flex items-center gap-4" data-nap="true"><span class="material-symbols-outlined text-secondary-fixed" aria-hidden="true">call</span>'
            f'<a class="hover:underline" href="tel:{TEL}">{PHONE}</a></div>')
BRAND = '<div class="font-display text-xl font-bold">Mortgage Bridge</div>'


def patch(t):
    if 'data-nap="true"' not in t:
        # simple footer used by articles, calculators, area pages and generated pages
        if re.search(r'<footer class="bg-primary text-on-primary py-10">', t) and BRAND in t:
            t = t.replace(BRAND, BRAND + "\n" + FOOTER_NAP, 1)
        # contact list in the large footers (homepage, property management, buying guide)
        m = re.search(r'<div class="flex items-center gap-4">\s*<span class="material-symbols-outlined text-secondary-fixed"[^>]*>mail</span>', t)
        if m:
            t = t[:m.start()] + CALL_ROW + "\n" + t[m.start():]
    # structured data: add the phone wherever our address or business entity is described
    def fix_ld(mm):
        raw = mm.group(1)
        try:
            data = json.loads(raw)
        except ValueError:
            return mm.group(0)
        changed = [False]

        def walk(o):
            if isinstance(o, dict):
                if o.get("name") == "Mortgage Bridge" and o.get("@type") in ("FinancialService", "Organization", "LocalBusiness"):
                    if o.get("telephone") != TEL:
                        o["telephone"] = TEL; changed[0] = True
                    if o.get("@type") == "FinancialService" and "address" not in o and o.get("url", "").rstrip("/") == "https://mortgagebrg.com.au":
                        o["address"] = {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": "St Leonards",
                                        "addressRegion": "NSW", "postalCode": "2065", "addressCountry": "AU"}
                        o["email"] = "service@mortgagebrg.com.au"
                        o["sameAs"] = [GBP]
                        o["hasMap"] = GBP
                        changed[0] = True
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)
        if not changed[0]:
            return mm.group(0)
        return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2) + "\n</script>"
    t = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, t, flags=re.S)
    return t


if __name__ == "__main__":
    for f in sorted(ROOT.glob("*.html")):
        if f.name == "mobile.html":
            continue
        old = f.read_text(encoding="utf-8")
        new = patch(old)
        if new != old:
            f.write_text(new, encoding="utf-8")
            print("updated", f.name)
