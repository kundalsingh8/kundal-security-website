# Kundal Integrated Security Pvt. Ltd. — Marketing Website (`kundalsecurity.com`)

Fast, static, SEO-first B2B marketing website built to rank **kundalsecurity.com** for **security guard services, surveillance, and facility management** across Mumbai and Maharashtra — while preserving existing `/jobs/` search traffic cleanly in a dedicated Careers hub.

## Why This Replaces the WordPress Template
- **Zero template/demo junk** (removes "Minimal Agency" reviews, fake team names, and `0+` counters)
- **Instant pre-rendered HTML** (28 static pages: 27 indexed + `404.html`, zero JS framework overhead, WebP imagery)
- **Local & Service SEO built in**: unique titles, meta descriptions, canonical URLs, `SecurityService` / `Service` / `FAQPage` / `JobPosting` / `Article` / `BreadcrumbList` JSON-LD, `sitemap.xml`, `robots.txt`
- **No duplicate cannibalization**: consistent `PSARA` spelling, single Mumbai rate range (`₹16,500+`), 301 redirects in both `vercel.json` and `_redirects`
- **Higher B2B conversion**: interactive Mumbai Guard Cost Estimator, KIS digital operations platform showcase (GPS attendance, QR patrol logs, visitor approvals), click-to-call/WhatsApp, and separate **Client Quote** vs. **Job Application** desks

## Site Structure (28 Pages)
- `/` — Flagship Mumbai Security Guard Services homepage + interactive cost estimator
- `/services/` + 7 dedicated service pages (Residential Society, Corporate Office, Industrial & Warehouse, Construction Site, Event & Bouncers, AI CCTV & Access Control, Facility Management)
- `/locations/` + 5 hyper-local landing pages (Mumbai, Andheri West, Virar/Vasai/Nalasopara, Thane & Bhiwandi, Pune)
- `/about/` — Company profile, CIN `U74999MH2018PTC309528`, compliance standards, offices
- `/blog/` + 2 high-intent buyer guides (Mumbai Guard Cost Guide, PSARA Verification Checklist)
- `/jobs/` + 4 job detail pages with `JobPosting` schema (cleanly separated from client lead flows)
- `/contact-us/`, `/privacy-policy/`, `/terms-of-use/`, `404.html`

## Local Preview & Regenerating Pages
No `npm install` or build step is required to deploy — all HTML files are already generated and committed.

To update shared company details (phone numbers, PSARA license number, addresses, navigation) across every page at once:
1. Edit `SITE` in `scripts/site_components.py`.
2. Regenerate all HTML pages, `sitemap.xml`, `robots.txt`, `vercel.json`, and `_redirects`:
   ```bash
   python3 scripts/build_site.py
   ```
3. Preview locally:
   ```bash
   python3 -m http.server 8080
   ```

## Launch & SEO Checklist (Before Going Live on `kundalsecurity.com`)
1. ~~**Add verified PSARA license number**~~ ✅ Added `PSA/L/97/MH/2026/FEB/3/•••• (masked online; full licence kept private for tender verification)` (valid `16/02/2026 – 15/02/2031`, Entire State of Maharashtra) and former name *Kundal Safety & Home Management Pvt. Ltd.* (same CIN `U74999MH2018PTC309528`). *(Keep the scanned PDF private — share directly during due diligence so directors' personal residential details aren't exposed publicly.)*
2. **Add real client testimonials & logos** (once approved by clients) on `/` and `/about/`.
3. **Deploy to Vercel, Netlify, or Cloudflare Pages** (zero build command, output directory `.`). All 301 redirects from duplicate WordPress URLs are pre-configured in `vercel.json` and `_redirects`.
4. **Consolidate sister domains**:
   - 301-redirect `kundalsecurity.in` → `https://kundalsecurity.com/`
   - Differentiate or consolidate overlapping pages on `kshmsecurity.com` to stop brand/keyword dilution.
5. **Fix Google Business Profile**:
   - Merge/verify the two duplicate Lokhandwala Complex listings into one primary profile linked to `https://kundalsecurity.com/`.
   - Collect real client reviews targeting **30–50+ reviews** in Lokhandwala / Andheri West / Virar.
6. **Submit `https://kundalsecurity.com/sitemap.xml`** in Google Search Console and request re-indexing of `/`, `/services/`, and `/locations/security-services-in-mumbai/`.
7. **Optional form backend**: Quote and job forms currently pre-fill and open WhatsApp cleanly with zero server setup. To also capture submissions by email/CRM, connect Formspree, Web3Forms, or an API endpoint in `assets/js/main.js`.
