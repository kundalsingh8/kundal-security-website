"""Shared configuration, HTML shell, navigation, footer, and JSON-LD helpers."""
from __future__ import annotations
import html
import json

SITE = {
    "domain": "https://kundalsecurity.com",
    "brand_short": "Kundal Security",
    "legal_name": "Kundal Integrated Security Pvt. Ltd.",
    "tagline": "PSARA-Compliant Security & Facility Services in Maharashtra",
    "cin": "U74999MH2018PTC309528",
    "founded": "2018",
    "experience_years": "8+ Years",
    "psara_number": "PSA/L/97/MH/2026/FEB/3/••••",
    "psara_issue_date": "16/02/2026",
    "psara_valid_until": "15/02/2031",
    "psara_valid": "16/02/2026 – 15/02/2031",
    "psara_scope": "Entire State of Maharashtra",
    "psara_label": "PSARA Licensed — Maharashtra",
    "today": "2026-12-23",
    "google_tag_id": "GT-NSVCDPMQ",
    "google_ads_id": "AW-17743705357",
    "phone_sales": "+91 98920 77653",
    "phone_sales_href": "+919892077653",
    "phone_sales_wa": "919892077653",
    "phone_ops": "+91 75063 61967",
    "phone_ops_href": "+917506361967",
    "email_sales": "contact@kundalsecurity.com",
    "email_hr": "hr@kundalsecurity.com",
    "hq_address": "R-73, 1st Floor, RNA Arcade, Lokhandwala Complex, Andheri West, Mumbai, Maharashtra 400053",
    "branch_address": "Vama Paradise, Global City, Rustomjee Global City, Virar West, Vasai-Virar, Maharashtra 401303",
    "google_rating": "4.9",
    "google_reviews": "13",
    "starting_rate": "₹16,500",
    "og_image": "https://kundalsecurity.com/assets/images/og-kundal-security.jpg?v=2",
}

CHECK_SVG = (
    '<svg class="check-icon" width="18" height="18" viewBox="0 0 20 20" fill="none" '
    'aria-hidden="true"><path d="M16.6 5.5L8.2 13.9L4 9.7" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
)

ARROW_SVG = (
    '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
    '<path d="M3 8H13M9 4L13 8L9 12" stroke="currentColor" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round"/></svg>'
)



SOCIALS = [
    (
        "Facebook",
        "https://www.facebook.com/kundalSecurity",
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-8h2.7l.4-3h-3.1V8.1c0-.9.3-1.5 1.5-1.5h1.6V3.9c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.4-4 4.1V10H7.5v3h2.7v8h3.3z"/></svg>',
    ),
    (
        "Instagram",
        "https://www.instagram.com/kundal_security_services/",
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
    ),
    (
        "LinkedIn",
        "https://www.linkedin.com/company/kundalsecurity/",
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.9 8.5H3.6V19h3.3V8.5zM5.2 3.5C4.1 3.5 3.3 4.3 3.3 5.3s.8 1.8 1.9 1.8 1.9-.8 1.9-1.8-.8-1.8-1.9-1.8zM20.4 13c0-3.1-1.7-4.6-3.9-4.6-1.8 0-2.6 1-3 1.7V8.5h-3.3V19h3.3v-5.6c0-1.5.3-2.9 2.1-2.9s1.8 1.7 1.8 3V19h3.3v-6h-.3z"/></svg>',
    ),
    (
        "X",
        "https://x.com/KundalSecurity",
        '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.2 3H21l-6.1 7 7.2 11h-5.6l-4.4-6.3L6.6 21H3.8l6.6-7.5L3.5 3h5.7l4 5.7L18.2 3zm-1 16.3h1.5L8.4 4.6H6.8l10.4 14.7z"/></svg>',
    ),
    (
        "YouTube",
        "https://www.youtube.com/@KUNDALSECURITY",
        '<svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 7.2a2.7 2.7 0 0 0-1.9-1.9C18 4.8 12 4.8 12 4.8s-6 0-7.7.5a2.7 2.7 0 0 0-1.9 1.9A28 28 0 0 0 2 12a28 28 0 0 0 .4 4.8 2.7 2.7 0 0 0 1.9 1.9c1.7.5 7.7.5 7.7.5s6 0 7.7-.5a2.7 2.7 0 0 0 1.9-1.9A28 28 0 0 0 22 12a28 28 0 0 0-.4-4.8zM10 15V9l5.2 3L10 15z"/></svg>',
    ),
]


def render_social_links(variant: str = "dark") -> str:
    cls = "social-links social-links--light" if variant == "light" else "social-links"
    items = "".join(
        f'<a class="social-link" href="{esc(url)}" target="_blank" rel="noopener noreferrer" aria-label="Kundal Security on {esc(name)}" title="{esc(name)}">{svg}</a>'
        for name, url, svg in SOCIALS
    )
    return f'<div class="{cls}" aria-label="Social media profiles">{items}</div>'


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def local_business_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "SecurityService",
        "@id": f"{SITE['domain']}/#organization",
        "name": SITE["legal_name"],
        "alternateName": [SITE["brand_short"], "Kundal Safety and Home Management Pvt. Ltd."],
        "url": SITE["domain"] + "/",
        "logo": f"{SITE['domain']}/assets/images/kundal-logo.png?v=3",
        "sameAs": [url for _, url, _ in SOCIALS],
        "image": SITE["og_image"],
        "telephone": SITE["phone_sales_href"],
        "email": SITE["email_sales"],
        "foundingDate": "2018-05-17",
        "identifier": [
            {"@type": "PropertyValue", "name": "CIN", "value": SITE["cin"]},
        ],
        "priceRange": "₹₹",
        "description": (
            "Active Maharashtra PSARA-licensed private security guard services (valid 16/02/2026 to 15/02/2031, Entire State of Maharashtra), residential society security, "
            "corporate office guarding, industrial security, AI-enabled CCTV monitoring, "
            "and facility management across Mumbai and Maharashtra."
        ),
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "R-73, 1st Floor, RNA Arcade, Lokhandwala Complex, Andheri West",
            "addressLocality": "Mumbai",
            "addressRegion": "Maharashtra",
            "postalCode": "400053",
            "addressCountry": "IN",
        },
        "areaServed": [
            {"@type": "City", "name": "Mumbai"},
            {"@type": "AdministrativeArea", "name": "Andheri West, Mumbai"},
            {"@type": "City", "name": "Thane"},
            {"@type": "City", "name": "Navi Mumbai"},
            {"@type": "City", "name": "Vasai-Virar"},
            {"@type": "City", "name": "Bhiwandi"},
            {"@type": "City", "name": "Pune"},
            {"@type": "State", "name": "Maharashtra"},
        ],
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": [
                    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"
                ],
                "opens": "00:00",
                "closes": "23:59",
            }
        ],
        "contactPoint": [
            {
                "@type": "ContactPoint",
                "telephone": SITE["phone_sales_href"],
                "contactType": "sales",
                "areaServed": "IN",
                "availableLanguage": ["English", "Hindi", "Marathi"],
            },
            {
                "@type": "ContactPoint",
                "telephone": SITE["phone_ops_href"],
                "contactType": "customer support",
                "areaServed": "IN",
                "availableLanguage": ["English", "Hindi", "Marathi"],
            },
        ],
    }


def breadcrumb_schema(items: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "name": name,
                "item": SITE["domain"] + path,
            }
            for i, (name, path) in enumerate(items)
        ],
    }


def faq_schema(faqs: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }


def service_schema(name: str, description: str, path: str, area: str = "Mumbai, Maharashtra") -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "description": description,
        "url": SITE["domain"] + path,
        "provider": {"@id": f"{SITE['domain']}/#organization"},
        "areaServed": area,
        "serviceType": name,
    }


def render_faqs(faqs: list[tuple[str, str]]) -> str:
    items = []
    for idx, (q, a) in enumerate(faqs):
        open_attr = " open" if idx == 0 else ""
        items.append(
            f'<details class="faq-item"{open_attr}>'
            f"<summary>{esc(q)}</summary>"
            f'<div class="faq-item__body"><p>{esc(a)}</p></div>'
            f"</details>"
        )
    return f'<div class="faq-list">{"".join(items)}</div>'


def render_breadcrumbs(items: list[tuple[str, str]]) -> str:
    parts = []
    for i, (name, path) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<span aria-current="page">{esc(name)}</span>')
        else:
            parts.append(f'<a href="{esc(path)}">{esc(name)}</a><span aria-hidden="true">/</span>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'


def render_cta_band(
    title: str = "Need Verified Security Guards Deployed Quickly?",
    subtitle: str = "Book a free on-site risk assessment in Mumbai, Thane, Virar, or Pune. Receive a transparent, compliance-ready proposal within 24 hours.",
) -> str:
    wa_text = "Hello%20Kundal%20Integrated%20Security%2C%20I%20need%20a%20security%20quote%20for%20my%20premises."
    return f"""
<section class="cta-band" aria-label="Request a security quote">
  <div class="container cta-band__inner">
    <div>
      <span class="eyebrow" style="color:var(--brass-500);">24/7 Operations Desk</span>
      <h2>{esc(title)}</h2>
      <p>{esc(subtitle)}</p>
    </div>
    <div class="btn-group">
      <a class="btn btn--primary" href="/contact-us/">Request Free Site Survey</a>
      <a class="btn btn--whatsapp" href="https://wa.me/{SITE['phone_sales_wa']}?text={wa_text}" target="_blank" rel="noopener noreferrer">WhatsApp Now</a>
      <a class="btn btn--outline-light tabular" href="tel:{SITE['phone_sales_href']}">Call {esc(SITE['phone_sales'])}</a>
    </div>
  </div>
</section>
"""


def render_header(active: str = "") -> str:
    def cur(key: str) -> str:
        return ' aria-current="page"' if active == key else ""

    return f"""
<a class="skip-link" href="#main-content">Skip to main content</a>
<div class="topbar">
  <div class="container topbar__inner">
    <div class="topbar__left">
      <span>{esc(SITE['psara_label'])}</span>
      <span class="topbar__sep" aria-hidden="true">|</span>
      <span>CIN: <span class="tabular">{esc(SITE['cin'])}</span></span>
    </div>
    <div class="topbar__right">
      <a class="topbar__email" href="mailto:{esc(SITE['email_sales'])}">{esc(SITE['email_sales'])}</a>
      <span class="topbar__sep topbar__email" aria-hidden="true">|</span>
      <a class="tabular" href="tel:{SITE['phone_ops_href']}">Ops: {esc(SITE['phone_ops'])}</a>
      <span class="topbar__sep" aria-hidden="true">|</span>
      <a class="tabular" href="tel:{SITE['phone_sales_href']}">Sales: {esc(SITE['phone_sales'])}</a>
    </div>
  </div>
</div>

<header class="site-header">
  <div class="container header__inner">
    <a class="brand" href="/" aria-label="Kundal Integrated Security Home">
      <img class="brand__logo" src="/assets/images/kundal-logo.webp?v=3" alt="Kundal Integrated Security logo" width="48" height="48">
      <span class="brand__text">
        <span class="brand__name">Kundal Integrated</span>
        <span class="brand__sub">Security Pvt. Ltd.</span>
      </span>
    </a>

    <nav class="nav" aria-label="Primary navigation">
      <div class="nav__item">
        <a class="nav__link" href="/services/"{cur('services')}>Services ▾</a>
        <div class="nav__dropdown" role="menu">
          <div class="nav__dropdown-label">Guarding Services</div>
          <a href="/services/security-services/residential-security-guards/">Residential Society Guards</a>
          <a href="/services/security-services/corporate-office-security/">Corporate &amp; Office Security</a>
          <a href="/services/security-services/industrial-warehouse-security/">Industrial &amp; Warehouse Security</a>
          <a href="/services/security-services/construction-site-security/">Construction Site Security</a>
          <a href="/services/security-services/event-security-crowd-management/">Event Security &amp; Crowd Control</a>
          <div class="nav__dropdown-label">Technology &amp; Facility</div>
          <a href="/services/surveillance-technology/">AI CCTV &amp; Access Control</a>
          <a href="/services/facility-management-support/">Facility Management &amp; Housekeeping</a>
          <a href="/services/" style="font-weight:700;color:var(--navy-900);border-top:1px solid var(--border);margin-top:0.3rem;padding-top:0.65rem;">View All Services →</a>
        </div>
      </div>

      <div class="nav__item">
        <a class="nav__link" href="/locations/"{cur('locations')}>Locations ▾</a>
        <div class="nav__dropdown" role="menu">
          <a href="/locations/security-services-in-mumbai/">Mumbai (All Suburbs)</a>
          <a href="/locations/security-services-in-andheri-west/">Andheri West</a>
          <a href="/locations/security-services-in-goregaon/">Goregaon</a>
          <a href="/locations/security-services-in-malad/">Malad</a>
          <a href="/locations/security-services-in-borivali/">Borivali</a>
          <a href="/locations/security-services-in-virar/">Virar, Vasai &amp; Nalasopara</a>
          <a href="/locations/security-services-in-thane/">Thane &amp; Bhiwandi</a>
          <a href="/locations/security-services-in-navi-mumbai/">Navi Mumbai</a>
          <a href="/locations/security-services-in-pune/">Pune</a>
          <a href="/locations/" style="font-weight:700;color:var(--navy-900);border-top:1px solid var(--border);margin-top:0.3rem;padding-top:0.65rem;">All 15 Locations →</a>
        </div>
      </div>

      <a class="nav__link" href="/about/"{cur('about')}>About</a>
      <a class="nav__link" href="/blog/"{cur('blog')}>Guides</a>
      <a class="nav__link nav__link--jobs" href="/jobs/"{cur('jobs')}>Careers</a>
      <a class="nav__link" href="/contact-us/"{cur('contact')}>Contact</a>
    </nav>

    <div class="header__actions">
      <a class="btn btn--outline btn--sm tabular" href="tel:{SITE['phone_sales_href']}">Call Us</a>
      <a class="btn btn--primary btn--sm" href="/contact-us/">Get Free Quote</a>
      <button class="menu-toggle" type="button" aria-label="Toggle menu" aria-expanded="false" aria-controls="mobile-drawer">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </div>

  <nav class="mobile-drawer" id="mobile-drawer" aria-label="Mobile navigation">
    <a href="/services/">Services</a>
    <a class="mobile-drawer__sub" href="/services/security-services/residential-security-guards/">Residential Society Guards</a>
    <a class="mobile-drawer__sub" href="/services/security-services/corporate-office-security/">Corporate &amp; Office Security</a>
    <a class="mobile-drawer__sub" href="/services/security-services/industrial-warehouse-security/">Industrial &amp; Warehouse</a>
    <a class="mobile-drawer__sub" href="/services/security-services/construction-site-security/">Construction Site Security</a>
    <a class="mobile-drawer__sub" href="/services/security-services/event-security-crowd-management/">Event Security &amp; Bouncers</a>
    <a class="mobile-drawer__sub" href="/services/surveillance-technology/">AI CCTV &amp; Access Control</a>
    <a class="mobile-drawer__sub" href="/services/facility-management-support/">Facility Management</a>
    <a href="/locations/">Locations (Mumbai, Virar, Thane, Pune)</a>
    <a href="/about/">About Kundal Security</a>
    <a href="/blog/">Pricing &amp; Compliance Guides</a>
    <a href="/jobs/">Careers / Guard Jobs</a>
    <a href="/contact-us/">Contact Us</a>
    <div class="mobile-drawer__cta">
      <a class="btn btn--primary" href="/contact-us/">Request a Free Site Survey</a>
      <a class="btn btn--whatsapp" href="https://wa.me/{SITE['phone_sales_wa']}" target="_blank" rel="noopener noreferrer">WhatsApp Sales ({esc(SITE['phone_sales'])})</a>
    </div>
  </nav>
</header>
"""


def render_footer() -> str:
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="brand" style="margin-bottom:1rem;">
          <img class="brand__logo" src="/assets/images/kundal-logo.webp?v=3" alt="Kundal Integrated Security logo" width="46" height="46">
          <span class="brand__text">
            <span class="brand__name" style="color:#fff;">Kundal Integrated</span>
            <span class="brand__sub" style="color:#a9b6c9;">Security Pvt. Ltd.</span>
          </span>
        </div>
        <p style="color:#a9b6c9;max-width:340px;font-size:0.9rem;line-height:1.6;">
          Verified private security guards, AI-enabled CCTV monitoring, and facility management across Mumbai and Maharashtra since 2018.
        </p>
        <p style="color:#d6dfeb;font-size:0.86rem;margin-top:0.9rem;">
          <strong>Head Office:</strong> {esc(SITE['hq_address'])}
        </p>
        <p style="color:#a9b6c9;font-size:0.84rem;margin-top:0.5rem;">
          <strong>Virar Branch:</strong> {esc(SITE['branch_address'])}
        </p>
        {render_social_links()}
      </div>

      <div>
        <div class="footer__heading">Security Services</div>
        <ul class="footer-links">
          <li><a href="/services/security-services/residential-security-guards/">Residential Society Guards</a></li>
          <li><a href="/services/security-services/corporate-office-security/">Corporate &amp; Office Security</a></li>
          <li><a href="/services/security-services/industrial-warehouse-security/">Industrial &amp; Warehouse Security</a></li>
          <li><a href="/services/security-services/construction-site-security/">Construction Site Security</a></li>
          <li><a href="/services/security-services/event-security-crowd-management/">Event Security &amp; Crowd Control</a></li>
          <li><a href="/services/surveillance-technology/">AI CCTV &amp; Access Control</a></li>
          <li><a href="/services/facility-management-support/">Facility Management</a></li>
        </ul>
      </div>

      <div>
        <div class="footer__heading">Locations &amp; Guides</div>
        <ul class="footer-links">
          <li><a href="/locations/security-services-in-mumbai/">Security Services in Mumbai</a></li>
          <li><a href="/locations/security-services-in-andheri-west/">Andheri West</a></li>
          <li><a href="/locations/security-services-in-goregaon/">Goregaon</a> · <a href="/locations/security-services-in-malad/">Malad</a> · <a href="/locations/security-services-in-borivali/">Borivali</a></li>
          <li><a href="/locations/security-services-in-jogeshwari/">Jogeshwari</a> · <a href="/locations/security-services-in-oshiwara/">Oshiwara</a> · <a href="/locations/security-services-in-versova/">Versova</a></li>
          <li><a href="/locations/security-services-in-juhu/">Juhu</a> · <a href="/locations/security-services-in-bandra/">Bandra &amp; BKC</a> · <a href="/locations/security-services-in-dadar/">Dadar</a></li>
          <li><a href="/locations/security-services-in-virar/">Virar, Vasai &amp; Nalasopara</a></li>
          <li><a href="/locations/security-services-in-thane/">Thane &amp; Bhiwandi</a></li>
          <li><a href="/locations/security-services-in-navi-mumbai/">Navi Mumbai</a></li>
          <li><a href="/locations/security-services-in-pune/">Pune</a></li>
          <li><a href="/blog/security-guard-cost-mumbai/">Guard Cost Guide (Mumbai)</a></li>
          <li><a href="/blog/how-to-choose-psara-security-agency-mumbai/">PSARA Verification Checklist</a></li>
        </ul>
      </div>

      <div>
        <div class="footer__heading">Contact &amp; Careers</div>
        <ul class="footer-links">
          <li><a class="tabular" href="tel:{SITE['phone_sales_href']}">Sales: {esc(SITE['phone_sales'])}</a></li>
          <li><a class="tabular" href="tel:{SITE['phone_ops_href']}">Ops: {esc(SITE['phone_ops'])}</a></li>
          <li><a href="mailto:{esc(SITE['email_sales'])}">{esc(SITE['email_sales'])}</a></li>
          <li><a href="mailto:{esc(SITE['email_hr'])}">HR: {esc(SITE['email_hr'])}</a></li>
          <li style="padding-top:0.4rem;"><a href="/about/">About Company</a></li>
          <li><a href="/jobs/">Job Openings (Careers)</a></li>
          <li><a href="/contact-us/">Request a Free Quote</a></li>
        </ul>
      </div>
    </div>

    <div class="footer-bottom">
      <span>© 2026 {esc(SITE['legal_name'])} · CIN <span class="tabular">{esc(SITE['cin'])}</span> · PSARA Licensed (Maharashtra, Valid till Feb 2031).</span>
      <span style="display:flex;gap:1.25rem;flex-wrap:wrap;align-items:center;">
        <a href="/privacy-policy/">Privacy Policy</a>
        <a href="/terms-of-use/">Terms of Use</a>
        <button type="button" class="footer-link-btn" data-open-consent>Cookie Settings</button>
        <a href="/sitemap.xml">Sitemap</a>
      </span>
    </div>
  </div>
</footer>

<aside class="cookie-banner" id="cookie-banner" role="dialog" aria-label="Analytics and cookie preferences" aria-live="polite" hidden>
  <p class="cookie-banner__text">We use Google Analytics &amp; Ads to measure inquiries. Analytics and ad cookies stay off unless you accept. <a href="/privacy-policy/">Privacy Notice</a></p>
  <div class="cookie-banner__actions">
    <button type="button" class="btn btn--outline-light btn--sm" data-consent-choice="denied">Decline</button>
    <button type="button" class="btn btn--primary btn--sm" data-consent-choice="granted">Accept</button>
  </div>
</aside>

<div class="mobile-action-bar" aria-label="Quick contact actions">
  <a class="btn btn--dark btn--sm tabular" href="tel:{SITE['phone_sales_href']}">Call Now</a>
  <a class="btn btn--whatsapp btn--sm" href="https://wa.me/{SITE['phone_sales_wa']}?text=Hello%20Kundal%20Integrated%20Security%2C%20I%20would%20like%20a%20quote." target="_blank" rel="noopener noreferrer">WhatsApp Quote</a>
</div>
"""


def render_google_tag() -> str:
    tag_id = SITE.get("google_tag_id", "")
    ads_id = SITE.get("google_ads_id", "")
    if not tag_id:
        return ""
    ads_cfg = f'gtag("config", "{ads_id}");' if ads_id else ""
    return f"""  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag("consent", "default", {{
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied",
      analytics_storage: "denied",
      functionality_storage: "granted",
      security_storage: "granted",
      wait_for_update: 500
    }});
    gtag("set", "ads_data_redaction", true);
    try {{
      if (localStorage.getItem("kis_analytics_consent") === "granted") {{
        gtag("consent", "update", {{
          ad_storage: "granted",
          ad_user_data: "granted",
          ad_personalization: "granted",
          analytics_storage: "granted"
        }});
      }}
    }} catch (_err) {{}}
    gtag("js", new Date());
    gtag("set", "linker", {{"domains": ["kundalsecurity.com"]}});
    gtag("config", "{tag_id}");
    {ads_cfg}
  </script>
  <script async src="https://www.googletagmanager.com/gtag/js?id={tag_id}"></script>"""


def render_page(
    *,
    path: str,
    title: str,
    description: str,
    body_html: str,
    active_nav: str = "",
    schemas: list[dict] | None = None,
    og_image: str | None = None,
    og_type: str = "website",
    preload_image: str | None = None,
) -> str:
    canonical = SITE["domain"] + path
    img = og_image or SITE["og_image"]
    all_schemas = [local_business_schema()] + (schemas or [])
    schema_tags = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
        for s in all_schemas
    )
    preload_tag = (
        f'<link rel="preload" as="image" href="{esc(preload_image)}" type="image/webp">'
        if preload_image
        else ""
    )

    return f"""<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#0F1B2D">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="icon" href="/assets/images/favicon.ico?v=3" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/images/favicon-32.png?v=3">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/images/apple-touch-icon.png?v=3">
  <meta property="og:locale" content="en_IN">
  <meta property="og:type" content="{esc(og_type)}">
  <meta property="og:site_name" content="{esc(SITE['legal_name'])}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{esc(img)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{esc(img)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preconnect" href="https://www.googletagmanager.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
  {preload_tag}
  <link rel="stylesheet" href="/assets/css/styles.css?v=8">
{render_google_tag()}
  {schema_tags}
</head>
<body>
{render_header(active_nav)}
<main id="main-content">
{body_html}
</main>
{render_footer()}
<script src="/assets/js/main.js?v=3" defer></script>
</body>
</html>
"""
