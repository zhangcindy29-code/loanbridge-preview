#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mortgage-broker-st-leonards.html: the office's own suburb. Written to be genuinely local rather than a
template swap: transport, the hospital, apartment lending. Built with build_pages helpers."""
import json
from pathlib import Path
import build_pages as bp
from build_pages import T, hero, h2, cards, ul, icon, SITE

GBP = "https://maps.google.com/?cid=8292788936360435908"
SLUG = "mortgage-broker-st-leonards"


def faq_block(items):
    return '<div class="space-y-3">' + "".join(
        f'<details class="rounded-xl border border-outline-variant/30 bg-surface-container-lowest p-5"><summary class="font-semibold text-primary cursor-pointer">{q}</summary>'
        f'<p class="text-on-surface-variant mt-3 leading-relaxed">{a}</p></details>' for q, a in items) + "</div>"


def build():
    bp.I18N.clear()
    faqs = [
        (T("Is there a mortgage broker in St Leonards?", "St Leonards 有贷款经纪人吗？"),
         T("Yes. Mortgage Bridge's office is at Suite 101/11 Chandos Street, St Leonards. You can meet us in person or online, in English, Mandarin, Cantonese or Vietnamese.",
           "有。Mortgage Bridge 的办公室在 Suite 101/11 Chandos Street, St Leonards。可以当面或线上沟通，支持英语、普通话、粤语和越南语。")),
        (T("How much does a mortgage broker cost?", "找贷款经纪人要花多少钱？"),
         T("For most home loans the lender pays the broker a commission, so you typically do not pay us directly. Brokers must tell you about the commissions they may receive, and any fee must be agreed in writing before work starts.",
           "大多数房贷由贷款机构向经纪人支付佣金，所以你一般不用直接付费。经纪人必须告诉你可能收到的佣金，如有收费，须在服务开始前书面确认。")),
        (T("What if my off-the-plan apartment values lower at settlement?", "楼花交割时估价低于合同价怎么办？"),
         T("The lender lends against its valuation, not the contract price, so a lower valuation means you need to cover the gap. It is worth checking your position well before settlement so there is time to plan.",
           "贷款机构按估价放款，而不是按合同价，所以估价偏低时差额要自己补。最好在交割前留足时间提前评估，以便做好准备。")),
        (T("Can medical professionals avoid LMI?", "医疗专业人士可以免 LMI 吗？"),
         T("Some lenders reduce or waive Lenders Mortgage Insurance for eligible medical professionals. The eligible occupations, deposit levels and loan limits differ between lenders and change, so we check current policy for your situation.",
           "部分贷款机构对符合条件的医疗专业人士减免贷款保险（LMI）。适用职业、首付比例和贷款上限各家不同，也会变化，我们会按你的情况核对最新政策。")),
    ]
    body = [hero(
        T("St Leonards · NSW 2065", "St Leonards · NSW 2065"),
        T("Mortgage broker in St Leonards", "St Leonards 贷款经纪人"),
        T("Our office is in St Leonards, at Suite 101/11 Chandos Street, a short walk from St Leonards station. We help buyers, investors and business owners across the Lower North Shore with home loans, refinancing and investment property, in English, Mandarin, Cantonese and Vietnamese.",
          "我们的办公室就在 St Leonards（Suite 101/11 Chandos Street），从 St Leonards 火车站步行即到。我们为下北岸的买房人、投资者和生意人提供房贷、转贷和投资房服务，支持英语、普通话、粤语和越南语。"))]
    body.append('<div class="flex flex-wrap gap-3 mt-6">'
                f'<a href="tel:+61477956268" class="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-primary text-on-primary font-bold hover:opacity-90 transition">{icon("call", "text-base")}<span data-noi18n="true">0477 956 268</span></a>'
                f'<a href="{GBP}" class="inline-flex items-center gap-2 px-6 py-3 rounded-xl border border-primary text-primary font-bold hover:bg-primary/5 transition">{icon("location_on", "text-base text-primary")}{T("View on Google Maps", "在 Google 地图查看")}</a>'
                f'<a href="#lead" class="inline-flex items-center gap-2 px-6 py-3 rounded-xl border border-primary text-primary font-bold hover:bg-primary/5 transition">{T("Request a callback", "预约回电")}</a></div>')

    body.append(h2(T("What St Leonards buyers often ask us about", "St Leonards 买房人常问的问题")))
    body.append(cards([
        ("apartment", T("Buying an apartment", "买公寓"),
         T("St Leonards and Crows Nest have a lot of apartments, including new and off-the-plan buildings. Lenders look at apartments more closely than houses: size, the building, the strata report and, for off-the-plan, what the valuation will be at settlement.",
           "St Leonards 和 Crows Nest 公寓很多，包括新楼和楼花。贷款机构审核公寓比独立屋更细：面积、楼盘、strata 报告，楼花还要看交割时的估价。")),
        ("local_hospital", T("Working at the hospital", "在医院工作"),
         T("Royal North Shore Hospital is right here in St Leonards. Some lenders reduce or waive LMI for eligible medical professionals, which can mean buying with a smaller deposit. Criteria differ, so we check them for you.",
           "Royal North Shore 医院就在 St Leonards。部分贷款机构对符合条件的医疗专业人士减免 LMI，首付可以更少。各家条件不同，我们帮你核对。")),
        ("trending_up", T("Investing nearby", "在附近投资"),
         T("Investors buying on the Lower North Shore need a loan set up for the long term, and someone to manage the tenancy. If you arrange your investment loan with us, new clients can get up to 12 months of free property management. Conditions apply.",
           "在下北岸买投资房，需要为长期持有设计贷款结构，也需要有人管理租赁。通过我们办理投资房贷款的新客户，最多可免 12 个月物业管理费，须符合相关条件。")),
        ("work", T("Self-employed and business owners", "自雇与生意人"),
         T("If you run your own business or earn through a company or trust, lenders assess that income in different ways. That is the kind of file we focus on.",
           "如果你自己做生意，或者收入经公司、信托走账，不同贷款机构的评估方式会不一样，这正是我们专注的领域。")),
    ]))

    body.append(h2(T("Visiting our office", "到访办公室")))
    body.append(ul([
        T("Address: Suite 101/11 Chandos Street, St Leonards NSW 2065.", "地址：Suite 101/11 Chandos Street, St Leonards NSW 2065。"),
        T("By train: St Leonards station on the North Shore line is a short walk away, and Crows Nest Metro station is nearby.", "火车：步行即可到达北岸线的 St Leonards 站，附近还有 Crows Nest 地铁站。"),
        T("Call 0477 956 268 to book a time, or meet us online if that suits you better.", "请致电 0477 956 268 预约时间，也可以选择线上沟通。"),
    ]))

    body.append(h2(T("Suburbs we help near St Leonards", "St Leonards 周边服务区域")))
    body.append(f'<p class="text-on-surface-variant leading-relaxed">{T("As well as St Leonards, we regularly help clients in Crows Nest, Wollstonecraft, Greenwich, Artarmon, Naremburn, Lane Cove and North Sydney, and across the rest of Sydney.", "除了 St Leonards，我们也经常为 Crows Nest、Wollstonecraft、Greenwich、Artarmon、Naremburn、Lane Cove、North Sydney 以及悉尼其他地区的客户服务。")}</p>'
                f'<p class="mt-3" data-noi18n="true"><a class="font-semibold text-primary underline" href="mortgage-broker-north-sydney.html">{T("Mortgage broker in North Sydney", "North Sydney 贷款经纪人")}</a> · '
                f'<a class="font-semibold text-primary underline" href="mortgage-broker-chatswood.html">{T("Mortgage broker in Chatswood", "Chatswood 贷款经纪人")}</a></p>')

    field = "w-full px-4 py-3 rounded-xl bg-on-primary text-on-surface placeholder-on-surface-variant/60 focus:outline-none focus:ring-2 focus:ring-secondary-fixed"
    body.append(h2(T("Talk to a broker in St Leonards", "联系 St Leonards 的贷款经纪人"), "lead"))
    body.append('<section class="p-6 md:p-9 rounded-2xl bg-primary text-on-primary">'
                f'<p class="text-on-primary/85 mb-6">{T("Tell us a little about you and a broker will call you back within 12 hours.", "简单告诉我们你的情况，顾问会在 12 小时内回电。")}</p>'
                '<form data-lead-form="St Leonards page lead" data-success-en="✓ Thanks! A specialist will call you within 12 hours." data-success-zh="✓ 已收到！顾问会在12小时内联系你。" class="grid sm:grid-cols-2 gap-4">'
                f'<input required id="sl-name" name="Name" aria-label="Your name" placeholder="Your name / 姓名" class="{field}"/>'
                f'<input required id="sl-contact" name="Contact" aria-label="Phone or WeChat" placeholder="Phone or WeChat / 电话或微信" class="{field}"/>'
                f'<select id="sl-type" name="Situation" aria-label="What do you need?" class="{field} sm:col-span-2">'
                + "".join(f"<option>{o}</option>" for o in [T("Buying my first home", "买第一套房"), T("Buying an apartment", "买公寓"), T("Refinancing", "转贷"),
                                                         T("Investment property", "投资房"), T("Self-employed loan", "自雇贷款"), T("Medical professional", "医疗专业人士")])
                + '</select>'
                f'<button type="submit" class="sm:col-span-2 px-8 py-3.5 rounded-xl bg-secondary-container text-on-surface font-bold shadow-lg hover:shadow-xl transition">{T("Request a callback", "预约回电")}</button>'
                '</form></section>')

    body.append(h2(T("Frequently asked questions", "常见问题")))
    body.append(faq_block(faqs))

    body.append(h2(T("Free tools", "免费工具")))
    body.append(cards([
        ("calculate", f'<a class="hover:underline" href="borrowing-power-calculator.html">{T("Borrowing power calculator", "借款能力计算器")}</a>', T("Estimate how much you may be able to borrow.", "估算你可能借到多少。")),
        ("receipt_long", f'<a class="hover:underline" href="stamp-duty-calculator-nsw.html">{T("NSW stamp duty calculator", "NSW 印花税计算器")}</a>', T("Including first home buyer exemptions.", "含首次置业免税和减免。")),
        ("shield_with_house", f'<a class="hover:underline" href="lmi-calculator.html">{T("LMI calculator", "LMI 计算器")}</a>', T("See your LMI and the deposit that removes it.", "看看 LMI 要多少，以及多少首付可以免掉。")),
    ], cols="md:grid-cols-3"))

    url = f"{SITE}/{SLUG}.html"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FinancialService", "name": "Mortgage Bridge", "url": SITE + "/", "telephone": "+61477956268",
         "email": "service@mortgagebrg.com.au", "image": f"{SITE}/assets/og-share.jpg", "hasMap": GBP, "sameAs": [GBP],
         "address": {"@type": "PostalAddress", "streetAddress": "Suite 101/11 Chandos Street", "addressLocality": "St Leonards",
                     "addressRegion": "NSW", "postalCode": "2065", "addressCountry": "AU"},
         "areaServed": [{"@type": "Place", "name": n} for n in ["St Leonards NSW 2065", "Crows Nest", "Wollstonecraft", "Greenwich", "Artarmon", "Naremburn", "Lane Cove", "North Sydney"]],
         "knowsLanguage": ["en", "zh", "yue", "vi"]},
        {"@type": "WebPage", "name": "Mortgage Broker St Leonards | Mortgage Bridge", "url": url},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
    ]}
    bp.page(SLUG, "Mortgage Broker St Leonards | Mortgage Bridge",
            "Mortgage broker based in St Leonards, near the station. Home loans, refinancing and investment lending in English, Mandarin, Cantonese and Vietnamese.",
            ld, "".join(body), T("Call us", "致电我们"), "tel:+61477956268",
            T("General information only; not credit advice. Lender criteria and policies vary and change. All loans are subject to lender approval.",
              "本页仅为一般信息，不构成信贷建议。贷款条件和政策因机构而异，并会变化。所有贷款均须经贷款机构批准。"))
    p = bp.OUT / f"{SLUG}.html"
    t = p.read_text(encoding="utf-8")
    old_copy = "© 2026 Mortgage Bridge. St Leonards, Sydney NSW."
    new_copy = "© 2026 Mortgage Bridge Pty Ltd ABN 66 700 684 519. St Leonards, Sydney NSW."
    t = t.replace(old_copy, new_copy)
    t = t.replace('"© 2026 Mortgage Bridge。悉尼 St Leonards。"', '"© 2026 Mortgage Bridge Pty Ltd ABN 66 700 684 519。悉尼 St Leonards。"')
    p.write_text(t, encoding="utf-8")


if __name__ == "__main__":
    build()
