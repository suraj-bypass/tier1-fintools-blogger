# Tier-1 FinTools Hub — Blogger + Adsterra

A 100% ready-to-upload Google Blogger (Blogspot) micro-tools website engineered for
Tier-1 (US/UK/CA/AU) traffic and high Adsterra CPM/viewability. Mobile-first, vanilla
CSS/JS, system fonts, no external libraries. All calculations run in the browser.

## File map

| Path | What it is |
|---|---|
| `theme/blogger-high-cpm-theme.xml` | Blogger theme — homepage tool grid, category tabs, search, Related Tools, 5 Adsterra slots |
| `tools/us-freelance-rate-calculator.html` | Freelance rate calculator (15.3% US SE tax) |
| `tools/loan-mortgage-payment-calculator.html` | Loan/mortgage calculator (USD/GBP/CAD/AUD) |
| `tools/subscription-cost-auditor.html` | Subscription cost auditor (annual + 5-year) |
| `tools/compound-interest-wealth-calculator.html` | Compound interest calculator (inflation toggle, year-by-year table) |
| `tools/creator-rpm-income-estimator.html` | Creator RPM income estimator (YouTube/Blog/TikTok) |
| `tools/us-paycheck-tax-calculator.html` | US paycheck & tax calculator (2025 federal + FICA + estimated state tax, all 50 states + DC) |
| `tools/credit-card-payoff-calculator.html` | Credit card payoff calculator (debt avalanche, up to 5 cards) |
| `tools/car-loan-vs-lease-calculator.html` | Car loan vs lease calculator (3- and 5-year net cost, equity, recommendation) |
| `tools/401k-retirement-calculator.html` | 401(k) retirement calculator (contributions + match + growth, 4% rule drawdown) |
| `tools/emergency-fund-runway-calculator.html` | Emergency fund & runway calculator (months covered, shortfall, time to target) |
| `pages/about-us.html` | About Us page |
| `pages/privacy-policy.html` | Privacy Policy (Adsterra/cookie disclosure) |
| `pages/terms-of-use.html` | Terms of Use |
| `pages/disclaimer.html` | Financial/calculator disclaimer |
| `pages/contact-us.html` | Contact Us (mailto form, no backend) |
| `import/blogger-import.xml` | 1-click Blogger import bundle — 5 tool posts + 5 static pages |
| `seo-and-traffic/robots-and-seo.txt` | robots.txt, header tags, sitemap URLs to paste in Blogger Settings |
| `seo-and-traffic/tier1-launch-pack.md` | 10 Pinterest pins, 5 Reddit/Quora templates, 3 video hooks |
| `AUDIT.md` | Automated self-audit results |

## 5-step deployment

1. **Theme:** Blogger → Theme → Restore → upload `theme/blogger-high-cpm-theme.xml`.
2. **Content:** Blogger → Settings → Manage blog → Import content → upload `import/blogger-import.xml` (5 posts + 5 pages in one click). Replace `YOUR-BLOG` with your real subdomain.
3. **SEO:** Paste the contents of `seo-and-traffic/robots-and-seo.txt` into Blogger Settings (custom robots.txt + header tags) and submit the sitemap in Google Search Console.
4. **Adsterra:** Create 5 ad units in Adsterra and paste each code inside the matching slot div (see slot map below). Replace the placeholder email in `pages/contact-us.html` with a real address.
5. **Verify:** Open the blog on mobile, open each tool, check a calculation, confirm ads render, then publish the launch pins/posts from `seo-and-traffic/tier1-launch-pack.md`.

## Adsterra slot map

| Slot | Location | Size |
|---|---|---|
| `ADSTERRA_SLOT_1_TOP_BANNER_728x90_320x50` | Below sticky header (theme) | 728×90 / 320×50 banner |
| `ADSTERRA_SLOT_2_IN_TOOL_300x250` | Above tool content on single posts (theme) | 300×250 |
| `ADSTERRA_SLOT_3_BELOW_RESULT_NATIVE` | Directly under each tool result — inside the 5 tool posts ONLY (removed from theme in Phase 2, so it renders once, no double-load) | Native ads |
| `ADSTERRA_SLOT_4_SIDEBAR_STICKY_160x600` | Desktop sticky sidebar (theme) | 160×600 |
| `ADSTERRA_SLOT_5_SOCIAL_BAR` | Right before `</body>` (theme) | Social Bar |

## Disclaimer

All calculators give estimates for general information only — not tax, legal, investment or financial advice.
