#!/usr/bin/env python3
"""Static site generator for Kundal Integrated Security Pvt. Ltd. (kundalsecurity.com).

Generates 25 SEO-optimized HTML pages plus sitemap.xml, robots.txt, 404.html,
vercel.json, and _redirects with zero third-party dependencies.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from site_components import (
    ARROW_SVG,
    CHECK_SVG,
    SITE,
    SOCIALS,
    breadcrumb_schema,
    esc,
    faq_schema,
    render_breadcrumbs,
    render_cta_band,
    render_faqs,
    render_page,
    render_social_links,
    service_schema,
)

ROOT = Path(__file__).resolve().parent.parent


def write(rel_path: str, content: str) -> None:
    target = ROOT / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# Reusable UI Blocks
# ---------------------------------------------------------------------------

SERVICES_DATA = [
    {
        "slug": "/services/security-services/residential-security-guards/",
        "cat": "Guarding Services",
        "title": "Residential Society Security",
        "short": "Trained, uniformed guards for co-operative housing societies (CHS), towers, and gated communities with visitor verification and night patrol.",
        "img": "/assets/images/residential-security-mumbai.webp?v=2",
        "alt": "Uniformed Kundal Security guard checking in a visitor on a tablet at a Mumbai residential housing society gate",
    },
    {
        "slug": "/services/security-services/corporate-office-security/",
        "cat": "Guarding Services",
        "title": "Corporate & Office Security",
        "short": "Front-desk access control, lobby etiquette, lady security guards, and after-hours protection for offices, IT parks, banks, and malls.",
        "img": "/assets/images/corporate-office-security.webp?v=2",
        "alt": "Professional female security officer welcoming a corporate visitor at a modern Mumbai office reception",
    },
    {
        "slug": "/services/security-services/industrial-warehouse-security/",
        "cat": "Guarding Services",
        "title": "Industrial & Warehouse Security",
        "short": "Loss prevention, loading-bay material checks, truck registers, and perimeter night patrolling for factories, godowns, and logistics hubs.",
        "img": "/assets/images/industrial-warehouse-security.webp?v=2",
        "alt": "Security supervisor inspecting a logistics warehouse loading bay in Maharashtra at dusk",
    },
    {
        "slug": "/services/security-services/construction-site-security/",
        "cat": "Guarding Services",
        "title": "Construction Site Security",
        "short": "Labour gatekeeping, steel/cement/equipment theft prevention, and round-the-clock site supervision for active building projects.",
        "img": "/assets/images/construction-site-security.webp?v=3",
        "alt": "Security guard in helmet and high-visibility vest managing visitor log at a Mumbai construction gate",
    },
    {
        "slug": "/services/security-services/event-security-crowd-management/",
        "cat": "Guarding Services",
        "title": "Event Security & Crowd Control",
        "short": "Blazer-clad event officers, bouncers, lady guards, and VIP escort teams for exhibitions, weddings, concerts, and corporate conferences.",
        "img": "/assets/images/event-crowd-security.webp?v=3",
        "alt": "Event security officers in tailored dark blazers managing guest entry at a Mumbai conference hall",
    },
    {
        "slug": "/services/surveillance-technology/",
        "cat": "Surveillance & Tech",
        "title": "AI CCTV & Access Control",
        "short": "HD IP cameras, 24/7 remote monitoring, biometric/RFID attendance, video door systems, boom barriers, and intrusion alarms.",
        "img": "/assets/images/cctv-control-room.webp?v=3",
        "alt": "Operator monitoring multi-screen CCTV displays inside a modern Mumbai security control room",
    },
    {
        "slug": "/services/facility-management-support/",
        "cat": "Facility Support",
        "title": "Facility Management & Housekeeping",
        "short": "One-vendor housekeeping, janitorial teams, waste segregation, front-desk concierge, and building maintenance technicians.",
        "img": "/assets/images/facility-management-mumbai.webp?v=3",
        "alt": "Uniformed housekeeping team maintaining a gleaming modern Mumbai commercial lobby",
    },
]

LOCATIONS_DATA = [
    ("/locations/security-services-in-mumbai/", "Mumbai (All Suburbs)", "Housing societies, corporate towers, malls & events"),
    ("/locations/security-services-in-andheri-west/", "Andheri West", "Head Office zone — rapid site survey & backup guards"),
    ("/locations/security-services-in-virar/", "Virar, Vasai & Nalasopara", "Branch Office zone — residential & industrial hubs"),
    ("/locations/security-services-in-thane/", "Thane & Bhiwandi", "Commercial complexes, godowns & logistics parks"),
    ("/locations/security-services-in-navi-mumbai/", "Navi Mumbai", "Vashi, Airoli IT parks, Belapur & Taloja MIDC"),
    ("/locations/security-services-in-pune/", "Pune", "IT parks, manufacturing units & gated communities"),
    ("/locations/security-services-in-goregaon/", "Goregaon", "NESCO, Nirlon Knowledge Park, Gokuldham & Film City"),
    ("/locations/security-services-in-malad/", "Malad", "Mindspace IT Park, Orlem, Evershine Nagar & Marve Rd"),
    ("/locations/security-services-in-borivali/", "Borivali", "IC Colony, Shimpoli, Gorai, Eksar & Dahisar belt"),
    ("/locations/security-services-in-jogeshwari/", "Jogeshwari", "JVLR offices, Oshiwara border, Behram Baug & WEH"),
    ("/locations/security-services-in-juhu/", "Juhu", "Juhu Scheme, JVPD, luxury bungalows & boutique hotels"),
    ("/locations/security-services-in-bandra/", "Bandra & BKC", "Pali Hill, Linking Road, Carter Road & BKC towers"),
    ("/locations/security-services-in-versova/", "Versova", "Yari Road, Seven Bungalows, studios & coastal CHS"),
    ("/locations/security-services-in-oshiwara/", "Oshiwara", "New Link Road, Mega Mall belt, studios & high-rises"),
    ("/locations/security-services-in-dadar/", "Dadar", "Shivaji Park, Dadar West/East, clinics & retail hubs"),
]

HOMEPAGE_SUBURB_LINKS = [
    ("/locations/security-services-in-borivali/", "Borivali"),
    ("/locations/security-services-in-malad/", "Malad"),
    ("/locations/security-services-in-goregaon/", "Goregaon"),
    ("/locations/security-services-in-jogeshwari/", "Jogeshwari"),
    ("/locations/security-services-in-oshiwara/", "Oshiwara"),
    ("/locations/security-services-in-versova/", "Versova"),
    ("/locations/security-services-in-juhu/", "Juhu"),
    ("/locations/security-services-in-bandra/", "Bandra & BKC"),
    ("/locations/security-services-in-dadar/", "Dadar"),
    ("/locations/security-services-in-navi-mumbai/", "Navi Mumbai"),
    ("/locations/", "All Maharashtra Locations"),
]


def render_service_cards(items=None) -> str:
    cards = []
    for svc in (items or SERVICES_DATA[:6]):
        cards.append(
            f"""<article class="service-card">
  <a class="service-card__media" href="{esc(svc['slug'])}">
    <img src="{esc(svc['img'])}" alt="{esc(svc['alt'])}" width="600" height="450" loading="lazy">
  </a>
  <div class="service-card__body">
    <div class="service-card__cat">{esc(svc['cat'])}</div>
    <h3><a href="{esc(svc['slug'])}">{esc(svc['title'])}</a></h3>
    <p>{esc(svc['short'])}</p>
    <a class="text-link" href="{esc(svc['slug'])}">Explore Service {ARROW_SVG}</a>
  </div>
</article>"""
        )
    return f'<div class="grid-3">{"".join(cards)}</div>'


def render_quote_estimator() -> str:
    return f"""
<div class="estimator" id="estimator">
  <form class="estimator__controls" id="quote-estimator" aria-label="Security guard cost estimator">
    <div>
      <span class="eyebrow">Transparent Budget Tool</span>
      <h2 style="font-size:clamp(1.45rem,2.4vw,1.9rem);">Estimate Monthly Guard Cost in Mumbai</h2>
      <p style="margin-top:0.4rem;font-size:0.94rem;color:var(--ink-500);">Get an indicative range before booking your free on-site assessment.</p>
    </div>

    <div class="field">
      <label for="est-site">Premises Type</label>
      <select id="est-site" name="site">
        <option value="residential">Housing Society / Residential CHS</option>
        <option value="corporate">Corporate Office / IT Park / Retail</option>
        <option value="industrial">Factory / Warehouse / Godown</option>
        <option value="construction">Construction Site</option>
        <option value="event">Event / Exhibition / Wedding (Daily)</option>
      </select>
    </div>

    <div class="field-row">
      <div class="field">
        <label for="est-guards">Number of Guards</label>
        <input id="est-guards" type="number" min="1" max="100" value="2">
      </div>
      <div class="field">
        <label for="est-shift">Shift Duration</label>
        <select id="est-shift">
          <option value="8">8-Hour Shift</option>
          <option value="12" selected>12-Hour Shift</option>
        </select>
      </div>
    </div>

    <div class="field">
      <label>Optional Add-Ons</label>
      <div class="checkbox-row">
        <label class="check-pill"><input id="est-lady" type="checkbox"> Lady Guard(s)</label>
        <label class="check-pill"><input id="est-cctv" type="checkbox"> CCTV Monitoring</label>
        <label class="check-pill"><input id="est-housekeeping" type="checkbox"> Housekeeping Staff</label>
      </div>
    </div>
  </form>

  <div class="estimator__result">
    <div>
      <span class="eyebrow" style="color:var(--brass-500);">Indicative Budget Range</span>
      <div class="estimator__price tabular" id="est-range">₹41,000 – ₹48,380 / month</div>
      <p class="estimator__note" id="est-detail">2 guards · 12-hour shift · Housing Society / Residential</p>
      <ul class="feature-list" style="margin-top:1.35rem;">
        <li>{CHECK_SVG}<span>Final quote accounts for Maharashtra minimum wages, statutory compliance &amp; site risk profile.</span></li>
        <li>{CHECK_SVG}<span>Uniforms, field supervision &amp; reliever/backup guard coverage included in scope.</span></li>
        <li>{CHECK_SVG}<span>Written proposal delivered within 24 hours of site survey.</span></li>
      </ul>
    </div>
    <div class="btn-group">
      <a class="btn btn--whatsapp" id="est-whatsapp" href="https://wa.me/{SITE['phone_sales_wa']}" target="_blank" rel="noopener noreferrer">Send Estimate on WhatsApp</a>
      <a class="btn btn--outline-light" href="/contact-us/">Formal Proposal</a>
    </div>
  </div>
</div>
"""


def render_kis_section() -> str:
    return """
<section class="section section--dark" id="technology">
  <div class="container">
    <div class="split split--wide-right">
      <div>
        <span class="eyebrow">Technology Advantage</span>
        <h2>Physical Guarding Backed by Our Own Digital Security Platform</h2>
        <p style="margin-top:0.9rem;font-size:1.02rem;">
          Most agencies still rely on paper registers and phone check-ins. Kundal Integrated Security equips deployments with our digital operations system (KIS) so society committees and facility heads see verified guard activity in real time.
        </p>
        <div class="app-features">
          <div class="app-feature">
            <h4>GPS-Verified Attendance</h4>
            <p>Geofenced shift check-in eliminates proxy attendance and confirms every post is manned on time.</p>
          </div>
          <div class="app-feature">
            <h4>QR Checkpoint Patrols</h4>
            <p>Guards scan site QR tags during night rounds, creating timestamped proof of basement and perimeter checks.</p>
          </div>
          <div class="app-feature">
            <h4>Digital Visitor Approval</h4>
            <p>Real-time guest, delivery, and contractor logs with resident or admin approval workflows.</p>
          </div>
          <div class="app-feature">
            <h4>Incident &amp; Handover Logs</h4>
            <p>Photo-backed incident reports, shift handovers, and escalation alerts for supervisors and clients.</p>
          </div>
        </div>
        <div class="btn-group" style="margin-top:1.85rem;">
          <a class="btn btn--primary" href="/contact-us/">Request a Live Demo</a>
          <a class="text-link" href="/services/surveillance-technology/">Explore Tech &amp; CCTV """ + ARROW_SVG + """</a>
        </div>
      </div>
      <div class="split__media">
        <img src="/assets/images/cctv-control-room.webp?v=3" alt="24/7 CCTV surveillance control room supporting Kundal Security field guards in Mumbai" width="1280" height="720" loading="lazy">
      </div>
    </div>
  </div>
</section>
"""


def render_client_form(default_service: str = "Residential Society Security", compact: bool = False) -> str:
    return f"""
<form class="clean-panel" data-inquiry-form="sales" aria-label="Request a free security quote">
  <div class="hp-field" aria-hidden="true"><label>Company website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <h3 style="margin-bottom:0.35rem;">{"Request a Free Site Survey" if not compact else "Get a Custom Quote"}</h3>
  <p style="font-size:0.9rem;color:var(--ink-500);margin-bottom:1.25rem;">Share your requirement for a tailored proposal and deployment timeline.</p>
  <div style="display:grid;gap:0.95rem;">
    <div class="field-row">
      <div class="field">
        <label for="f-name-{esc(default_service[:6])}">Your Name *</label>
        <input id="f-name-{esc(default_service[:6])}" name="name" type="text" required placeholder="Full name">
      </div>
      <div class="field">
        <label for="f-phone-{esc(default_service[:6])}">Phone / WhatsApp *</label>
        <input id="f-phone-{esc(default_service[:6])}" name="phone" type="tel" required placeholder="+91 98XXX XXXXX">
      </div>
    </div>
    <div class="field-row">
      <div class="field">
        <label for="f-company-{esc(default_service[:6])}">Society / Company Name</label>
        <input id="f-company-{esc(default_service[:6])}" name="company" type="text" placeholder="Optional">
      </div>
      <div class="field">
        <label for="f-loc-{esc(default_service[:6])}">Site Area / City *</label>
        <input id="f-loc-{esc(default_service[:6])}" name="location" type="text" required placeholder="e.g., Andheri West, Thane, Virar">
      </div>
    </div>
    <div class="field-row">
      <div class="field">
        <label for="f-svc-{esc(default_service[:6])}">Service Needed</label>
        <select id="f-svc-{esc(default_service[:6])}" name="service">
          {''.join(
              f'<option{" selected" if opt == default_service else ""}>{esc(opt)}</option>'
              for opt in [
                  "Residential Society Security",
                  "Corporate & Office Security",
                  "Industrial & Warehouse Security",
                  "Construction Site Security",
                  "Event Security & Crowd Control",
                  "AI CCTV & Access Control",
                  "Facility Management & Housekeeping",
              ]
          )}
        </select>
      </div>
      <div class="field">
        <label for="f-guards-{esc(default_service[:6])}">Approx. Guards / Staff</label>
        <input id="f-guards-{esc(default_service[:6])}" name="guards" type="text" placeholder="e.g., 4 guards (2 day / 2 night)">
      </div>
    </div>
    <div class="field">
      <label for="f-notes-{esc(default_service[:6])}">Requirement Details</label>
      <textarea id="f-notes-{esc(default_service[:6])}" name="notes" rows="3" placeholder="Shift hours, lady guard need, CCTV integration, expected start date..."></textarea>
    </div>
    <label class="consent-row" for="f-consent-{esc(default_service[:6])}"><input id="f-consent-{esc(default_service[:6])}" name="consent" type="checkbox" required><span>I agree to share these details via WhatsApp to receive a quotation or site-survey callback from Kundal Integrated Security Pvt. Ltd. (<a href="/privacy-policy/">Privacy Notice</a>).</span></label>
    <button class="btn btn--primary" type="submit" style="width:100%;">Request Free Quote via WhatsApp</button>
    <div class="form-status" role="status" aria-live="polite"></div>
    <p style="font-size:0.8rem;color:var(--ink-500);margin:0;">
      Prefer email or phone? Write to <a href="mailto:{esc(SITE['email_sales'])}" style="text-decoration:underline;">{esc(SITE['email_sales'])}</a> or call <a class="tabular" href="tel:{SITE['phone_sales_href']}" style="text-decoration:underline;">{esc(SITE['phone_sales'])}</a>. Looking for a guard job? Visit <a href="/jobs/" style="text-decoration:underline;font-weight:600;">Careers</a>.
    </p>
  </div>
</form>
"""


# ---------------------------------------------------------------------------
# 1. HOMEPAGE
# ---------------------------------------------------------------------------

def build_home() -> tuple[str, str]:
    faqs = [
        (
            "How much do security guard services cost in Mumbai?",
            "Indicative pricing starts from ₹16,500 per guard per month depending on 8-hour or 12-hour shifts, site type (housing society vs. corporate office vs. industrial warehouse), lady guard requirements, and statutory compliance terms. Contact us for a custom written quotation after a free site survey.",
        ),
        (
            "Is Kundal Integrated Security Pvt. Ltd. PSARA-licensed and verified?",
            "Yes. Kundal Integrated Security Pvt. Ltd. (formerly Kundal Safety & Home Management Pvt. Ltd., incorporated May 2018, CIN U74999MH2018PTC309528) holds an active Maharashtra PSARA Licence (Ref: PSA/L/97/MH/2026/FEB/3/••••, last 4 digits masked online to prevent misuse), valid from 16/02/2026 to 15/02/2031 for the entire State of Maharashtra. The full licence number and watermarked copy are shared during site surveys or tender due diligence, and the original licence is displayed at our Andheri West office.",
        ),
        (
            "Which areas in Mumbai and Maharashtra do you serve?",
            "Our Head Office is in Lokhandwala Complex, Andheri West, Mumbai, with a branch office in Virar West. We deploy guards across Mumbai suburbs (Andheri, Bandra, Goregaon, Malad, Kandivali, Borivali, Powai, Dadar, Lower Parel), Navi Mumbai, Thane, Bhiwandi, Vasai-Virar, Palghar, and Pune.",
        ),
        (
            "Do you provide lady security guards and night-shift-only guards?",
            "Yes. We deploy trained lady security guards for schools, hospitals, corporate receptions, malls, and housing societies, and offer both 24/7 round-the-clock posts and night-shift-only guarding plans.",
        ),
        (
            "How quickly can guards be deployed and what if a guard is absent?",
            "After confirming site requirements and documentation, standard deployments start within 48 to 72 hours (faster for urgent backup or events). Every contract includes field supervisor oversight and backup reliever support so your post is never left unmanned.",
        ),
        (
            "Where can candidates apply for security guard jobs instead?",
            "Our homepage is for businesses and housing societies hiring security services. Job seekers applying for Security Guard, Lady Guard, Supervisor, or Housekeeping roles can apply directly on our dedicated Careers page (/jobs/) or contact HR at hr@kundalsecurity.com.",
        ),
    ]

    body = f"""
<section class="hero">
  <div class="hero__media">
    <img src="/assets/images/hero-mumbai-security.webp?v=2" alt="Senior Kundal Integrated Security officer on duty inside a modern Mumbai corporate tower lobby" width="1600" height="900" fetchpriority="high">
  </div>
  <div class="hero__scrim" aria-hidden="true"></div>
  <div class="container">
    <div class="hero__inner">
      <div class="hero__kicker">Mumbai &amp; Maharashtra · Since 2018</div>
      <h1>PSARA-Licensed Security Guard Services in Mumbai</h1>
      <p class="hero__lead">
        Trained, background-verified guards, AI-enabled CCTV monitoring, and facility management for housing societies, corporate offices, warehouses, construction sites, and events — backed by GPS attendance and 24/7 supervision.
      </p>
      <div class="btn-group">
        <a class="btn btn--primary" href="/contact-us/">Request a Free Site Survey</a>
        <a class="btn btn--outline-light tabular" href="tel:{SITE['phone_sales_href']}">Call {esc(SITE['phone_sales'])}</a>
      </div>
      <div class="hero__trust">
        <span class="hero__trust-item"><strong>{esc(SITE['google_rating'])}★</strong> Google Rating (Andheri West)</span>
        <span class="hero__trust-item"><strong>24/7</strong> Control Room &amp; Relievers</span>
        <span class="hero__trust-item"><strong>GPS &amp; QR</strong> Digital Patrol Tracking</span>
      </div>
    </div>
  </div>
</section>

<section class="metrics-strip" aria-label="Company credentials">
  <div class="container">
    <div class="metrics-grid">
      <div class="metric">
        <div class="metric__value tabular">Since 2018</div>
        <div class="metric__label">Active Private Limited Company ({esc(SITE['experience_years'])})</div>
      </div>
      <div class="metric">
        <div class="metric__value">PSARA Licensed</div>
        <div class="metric__label">Entire Maharashtra · Valid till Feb 2031</div>
      </div>
      <div class="metric">
        <div class="metric__value tabular">From {esc(SITE['starting_rate'])}</div>
        <div class="metric__label">Indicative Monthly Rate / Guard</div>
      </div>
      <div class="metric">
        <div class="metric__value">2 Offices</div>
        <div class="metric__label">Andheri West (HQ) &amp; Virar West Branch</div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header section-header--split">
      <div>
        <span class="eyebrow">Core Capabilities</span>
        <h2>Integrated Security &amp; Facility Services Built for Mumbai Premises</h2>
        <p>From 1-guard small housing societies to multi-shift corporate parks and industrial godowns — every deployment combines disciplined manpower with field supervision.</p>
      </div>
      <a class="text-link" href="/services/">Compare All Services {ARROW_SVG}</a>
    </div>
    {render_service_cards(SERVICES_DATA[:6])}
    <div style="margin-top:1.75rem;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:1rem;padding:1.25rem 1.5rem;background:var(--surface-warm);border:1px solid var(--border);border-radius:var(--radius-md);">
      <div>
        <strong style="font-family:var(--font-display);color:var(--navy-900);">Also need Housekeeping, Concierge &amp; Building Maintenance?</strong>
        <p style="font-size:0.9rem;color:var(--ink-500);margin:0.15rem 0 0;">Bundle security and facility management under a single accountable supervisor and invoice.</p>
      </div>
      <a class="btn btn--outline btn--sm" href="/services/facility-management-support/">Explore Facility Management</a>
    </div>
  </div>
</section>

{render_kis_section()}

<section class="section section--warm" id="pricing">
  <div class="container">
    {render_quote_estimator()}
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">How Deployment Works</span>
      <h2>From Site Audit to Verified Guards in Four Clear Steps</h2>
      <p>No vague promises — a structured onboarding checklist for housing society committees, builders, and corporate facility managers.</p>
    </div>
    <div class="steps-grid">
      <div class="step-card">
        <div class="step-card__num">01 / ASSESSMENT</div>
        <h3>Free Site Survey</h3>
        <p>Our area officer visits your premises to map entry gates, blind spots, night risks, parking flow, and shift count.</p>
      </div>
      <div class="step-card">
        <div class="step-card__num">02 / PROPOSAL</div>
        <h3>Transparent Quotation</h3>
        <p>Receive a clear monthly rate sheet covering shift hours, uniforms, supervisor visits, reliever rules, and compliance terms.</p>
      </div>
      <div class="step-card">
        <div class="step-card__num">03 / DEPLOYMENT</div>
        <h3>Verified Onboarding</h3>
        <p>Aadhaar, PAN, and police-verified guards briefed on site SOPs, visitor logs, fire safety, and emergency contacts.</p>
      </div>
      <div class="step-card">
        <div class="step-card__num">04 / OVERSIGHT</div>
        <h3>24/7 Supervision</h3>
        <p>Surprise night checks, GPS attendance tracking, QR patrol verification, and rapid backup replacement whenever required.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--warm">
  <div class="container">
    <div class="section-header section-header--split">
      <div>
        <span class="eyebrow">Service Coverage</span>
        <h2>Dedicated Local Response Across Mumbai &amp; Maharashtra</h2>
        <p>Headquartered in Lokhandwala Complex, Andheri West with a Virar West branch office for fast supervisor visits and backup deployment.</p>
      </div>
      <a class="text-link" href="/locations/">View All Service Areas {ARROW_SVG}</a>
    </div>
    <div class="location-grid">
      {"".join(
          f'<a class="location-card" href="{esc(slug)}"><div><div class="location-card__name">{esc(name)}</div><div class="location-card__meta">{esc(meta)}</div></div><span class="text-link" style="margin-top:0.9rem;font-size:0.84rem;">Local Page {ARROW_SVG}</span></a>'
          for slug, name, meta in LOCATIONS_DATA[:6]
      )}
    </div>
    <div style="margin-top:1.35rem;display:flex;flex-wrap:wrap;align-items:center;gap:0.55rem;">
      <span style="font-size:0.84rem;font-weight:600;color:var(--ink-500);margin-right:0.25rem;">Also serving nearby hubs:</span>
      {"".join(f'<a class="area-chip" href="{esc(slug)}" style="text-decoration:none;">{esc(label)}</a>' for slug, label in HOMEPAGE_SUBURB_LINKS)}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split">
      <div>
        <span class="eyebrow">Why Committees &amp; Businesses Choose Us</span>
        <h2>Accountable Guarding Without Agency Excuses</h2>
        <p style="margin-top:0.75rem;">
          Operating in Mumbai since 2018 (CIN <span class="tabular">{esc(SITE['cin'])}</span>), Kundal Integrated Security focuses on fundamentals that keep premises calm: alert guards, verified paperwork, local supervision, and clear billing.
        </p>
        <ul class="feature-list" style="margin-top:1.35rem;">
          <li>{CHECK_SVG}<span><strong>Verified Manpower:</strong> Aadhaar, PAN, address, and police verification records maintained for deployed staff.</span></li>
          <li>{CHECK_SVG}<span><strong>Strict Alertness Policy:</strong> Surprise night-patrol checks by field officers to prevent sleeping on duty.</span></li>
          <li>{CHECK_SVG}<span><strong>Single-Window Support:</strong> Dedicated area officer plus 24/7 phone/WhatsApp escalation lines.</span></li>
          <li>{CHECK_SVG}<span><strong>Hybrid Tech Option:</strong> Pair physical guards with AI CCTV alerts, biometrics, boom barriers, and digital logs.</span></li>
          <li>{CHECK_SVG}<span><strong>Flexible Scale:</strong> Custom plans starting from 1–2 guards for small societies up to full multi-building teams.</span></li>
        </ul>
        <div class="btn-group" style="margin-top:1.75rem;">
          <a class="btn btn--dark" href="/about/">About Our Company</a>
          <a class="text-link" href="/blog/how-to-choose-psara-security-agency-mumbai/">PSARA Checklist {ARROW_SVG}</a>
        </div>
      </div>
      <div>
        {render_client_form("Residential Society Security", compact=True)}
      </div>
    </div>
  </div>
</section>

<section class="section section--warm">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">Frequently Asked Questions</span>
      <h2>Questions Societies &amp; Businesses Ask Before Hiring</h2>
    </div>
    {render_faqs(faqs)}
  </div>
</section>

<section class="section section--compact">
  <div class="container">
    <div class="notice-banner">
      <div>
        <strong>Looking for a Security Guard, Lady Guard, Supervisor, or Housekeeping Job in Mumbai?</strong>
        <div style="font-size:0.88rem;color:var(--ink-700);margin-top:0.2rem;">Apply directly with HR — no brokerage or agency fees. Call/WhatsApp +91 98920 77653.</div>
      </div>
      <a class="btn btn--dark btn--sm" href="/jobs/">View Open Jobs</a>
    </div>
  </div>
</section>

{render_cta_band()}
"""
    html_out = render_page(
        path="/",
        title="Security Guard Services in Mumbai | Kundal Integrated Security Pvt. Ltd.",
        description="PSARA-compliant security guard services in Mumbai for housing societies, corporate offices, warehouses, construction sites & events. Andheri West HQ. Free site survey: +91 98920 77653.",
        body_html=body,
        schemas=[
            {
                "@context": "https://schema.org",
                "@type": "WebSite",
                "name": SITE["legal_name"],
                "url": SITE["domain"] + "/",
            },
            faq_schema(faqs),
        ],
        preload_image="/assets/images/hero-mumbai-security.webp?v=2",
    )
    return "index.html", html_out


# ---------------------------------------------------------------------------
# 2. SERVICE PAGES (Reusable Template with Unique Rich Content)
# ---------------------------------------------------------------------------

def build_service_page(
    *,
    path: str,
    rel_file: str,
    eyebrow: str,
    h1: str,
    title: str,
    description: str,
    lead: str,
    img: str,
    img_alt: str,
    intro_heading: str,
    intro_paragraphs: list[str],
    duties: list[tuple[str, str]],
    industries: list[str],
    faqs: list[tuple[str, str]],
    default_service: str,
    area_note: str = "Mumbai, Thane, Navi Mumbai, Vasai-Virar & Pune",
) -> tuple[str, str]:
    crumbs = [("Home", "/"), ("Services", "/services/"), (default_service, path)]
    duties_html = "".join(
        f'<li>{CHECK_SVG}<span><strong>{esc(k)}:</strong> {esc(v)}</span></li>'
        for k, v in duties
    )
    industries_html = "".join(f'<span class="area-chip">{esc(i)}</span>' for i in industries)
    paras_html = "".join(f"<p>{esc(p)}</p>" for p in intro_paragraphs)
    related = [s for s in SERVICES_DATA if s["slug"] != path][:3]

    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <div class="page-hero__grid">
      <div>
        <span class="eyebrow" style="color:var(--brass-500);">{esc(eyebrow)}</span>
        <h1>{esc(h1)}</h1>
        <p class="page-hero__lead">{esc(lead)}</p>
        <div class="btn-group">
          <a class="btn btn--primary" href="#quote">Get a Free Quote</a>
          <a class="btn btn--whatsapp" href="https://wa.me/{SITE['phone_sales_wa']}?text={esc('Hello%20Kundal%20Security%2C%20I%20am%20interested%20in%20' + default_service.replace(' ', '%20') + '.')}" target="_blank" rel="noopener noreferrer">WhatsApp Now</a>
        </div>
      </div>
      <div class="page-hero__media">
        <img src="{esc(img)}" alt="{esc(img_alt)}" width="1200" height="900">
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split">
      <div>
        <span class="eyebrow">Scope &amp; Duties</span>
        <h2>{esc(intro_heading)}</h2>
        <div style="margin-top:1rem;">{paras_html}</div>
        <h3 style="margin-top:1.75rem;margin-bottom:0.85rem;">Key On-Site Responsibilities</h3>
        <ul class="feature-list">{duties_html}</ul>
        <h3 style="margin-top:1.75rem;margin-bottom:0.35rem;">Premises We Serve</h3>
        <p style="font-size:0.9rem;color:var(--ink-500);margin:0;">Service coverage: {esc(area_note)}.</p>
        <div class="area-chips">{industries_html}</div>
      </div>
      <div id="quote">
        {render_client_form(default_service, compact=True)}
        <div class="clean-panel clean-panel--warm" style="margin-top:1.15rem;">
          <h3 style="font-size:1.02rem;margin-bottom:0.5rem;">Why Partner With Kundal Security</h3>
          <ul class="feature-list">
            <li>{CHECK_SVG}<span>PSARA-compliant company operating since 2018 (CIN {esc(SITE['cin'])}).</span></li>
            <li>{CHECK_SVG}<span>Aadhaar, PAN &amp; police verification documentation before deployment.</span></li>
            <li>{CHECK_SVG}<span>Optional KIS digital attendance, QR patrol tags &amp; CCTV integration.</span></li>
            <li>{CHECK_SVG}<span>24/7 field supervisor checks and guaranteed reliever backup.</span></li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--warm">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">Common Questions</span>
      <h2>FAQs — {esc(default_service)}</h2>
    </div>
    {render_faqs(faqs)}
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">Related Solutions</span>
      <h2>Other Services You May Need</h2>
    </div>
    {render_service_cards(related)}
  </div>
</section>

{render_cta_band()}
"""
    html_out = render_page(
        path=path,
        title=title,
        description=description,
        body_html=body,
        active_nav="services",
        schemas=[
            breadcrumb_schema(crumbs),
            service_schema(default_service, description, path, area_note),
            faq_schema(faqs),
        ],
        og_image=SITE["domain"] + img,
    )
    return rel_file, html_out


def build_services_hub() -> tuple[str, str]:
    crumbs = [("Home", "/"), ("Services", "/services/")]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">Complete Service Portfolio</span>
    <h1>Security Guard, Surveillance &amp; Facility Management Services</h1>
    <p class="page-hero__lead">Integrated manpower and technology protection for Mumbai housing societies, commercial offices, industrial plants, construction sites, and events — backed by 24/7 supervision.</p>
    <div class="btn-group">
      <a class="btn btn--primary" href="/contact-us/">Request a Free Site Survey</a>
      <a class="btn btn--outline-light tabular" href="tel:{SITE['phone_sales_href']}">Call {esc(SITE['phone_sales'])}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">All 7 Core Verticals</span>
      <h2>Tailored Security Plans — Not One-Size-Fits-All Manpower</h2>
    </div>
    {render_service_cards(SERVICES_DATA)}
  </div>
</section>

<section class="section section--warm">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">At a Glance</span>
      <h2>Compare Deployment Types &amp; Indicative Budgets</h2>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Service Vertical</th>
            <th>Ideal For</th>
            <th>Shift Options</th>
            <th>Indicative Starting Rate</th>
          </tr>
        </thead>
        <tbody>
          <tr><td><a href="/services/security-services/residential-security-guards/"><strong>Residential Society Guards</strong></a></td><td>CHS, apartments, gated villas</td><td>8-hr / 12-hr / Night-only</td><td class="tabular">From ₹16,500 / guard / mo</td></tr>
          <tr><td><a href="/services/security-services/corporate-office-security/"><strong>Corporate &amp; Office Security</strong></a></td><td>Offices, IT parks, banks, malls</td><td>8-hr / 12-hr / 24×7</td><td class="tabular">From ₹18,500 / guard / mo</td></tr>
          <tr><td><a href="/services/security-services/industrial-warehouse-security/"><strong>Industrial &amp; Warehouse</strong></a></td><td>Factories, godowns, MIDC hubs</td><td>8-hr / 12-hr / Night patrol</td><td class="tabular">From ₹17,500 / guard / mo</td></tr>
          <tr><td><a href="/services/security-services/construction-site-security/"><strong>Construction Site Security</strong></a></td><td>Active towers, infra &amp; yards</td><td>12-hr / 24×7 + supervisor</td><td class="tabular">From ₹16,500 / guard / mo</td></tr>
          <tr><td><a href="/services/security-services/event-security-crowd-management/"><strong>Event Security &amp; Bouncers</strong></a></td><td>Exhibitions, concerts, weddings</td><td>Per shift / per day</td><td class="tabular">From ₹1,800 / guard / shift</td></tr>
          <tr><td><a href="/services/surveillance-technology/"><strong>AI CCTV &amp; Access Control</strong></a></td><td>Remote monitoring &amp; gates</td><td>24×7 monitoring / AMC</td><td class="tabular">Custom site quotation</td></tr>
          <tr><td><a href="/services/facility-management-support/"><strong>Facility Management</strong></a></td><td>Housekeeping, waste, maintenance</td><td>Daily shift / monthly contract</td><td class="tabular">Custom site quotation</td></tr>
        </tbody>
      </table>
    </div>
    <p style="font-size:0.85rem;color:var(--ink-500);margin-top:0.85rem;">Rates shown are indicative starting points for standard Mumbai sites. Final commercial proposals reflect Maharashtra minimum wages, shift structure, statutory compliance (GST/PF/ESIC as applicable), and risk level.</p>
  </div>
</section>

{render_kis_section()}
{render_cta_band()}
"""
    return (
        "services/index.html",
        render_page(
            path="/services/",
            title="Security Services in Mumbai | Guarding, CCTV & Facility Management — Kundal Security",
            description="Explore PSARA-compliant security guard services, corporate & society guarding, industrial security, event bouncers, AI CCTV monitoring, and housekeeping across Mumbai & Maharashtra.",
            body_html=body,
            active_nav="services",
            schemas=[breadcrumb_schema(crumbs)],
        ),
    )


def build_all_service_pages() -> list[tuple[str, str]]:
    specs = [
        dict(
            path="/services/security-services/residential-security-guards/",
            rel_file="services/security-services/residential-security-guards/index.html",
            eyebrow="Housing Society Security",
            h1="Residential Security Guard Services in Mumbai",
            title="Residential Security Guards for Housing Societies in Mumbai | Kundal Security",
            description="Trained, verified residential security guards for CHS housing societies, apartments, and gated communities in Mumbai. Night patrol, visitor logs & lady guards available.",
            lead="Keep your Co-Operative Housing Society (CHS), residential tower, or gated community calm and protected 24/7 with polite, alert, and background-verified guards.",
            img="/assets/images/residential-security-mumbai.webp?v=2",
            img_alt="Security guard verifying a visitor with a digital tablet at a Mumbai housing society gate",
            intro_heading="Reliable Day & Night Protection Built for Housing Societies",
            intro_paragraphs=[
                "Residential committees deal with daily visitor surges, delivery riders, domestic staff movement, parking friction, and late-night safety concerns. Kundal Integrated Security Pvt. Ltd. trains guards specifically for society etiquette alongside firm access control.",
                "Whether your society needs 1–2 dependable guards or a full 12-guard multi-wing deployment with a site supervisor, we maintain complete verification files and conduct surprise night rounds.",
            ],
            duties=[
                ("Gate & Visitor Verification", "Structured logging of guests, cabs, contractors, and couriers before allowing entry."),
                ("Vehicle & Parking Control", "Stickers, guest parking logs, ambulance/fire-lane clearance, and boom barrier operation."),
                ("Night Patrolling & Alertness", "Active basement, lobby, terrace, and compound rounds supported by optional QR patrol tags."),
                ("Delivery & Parcel Handling", "Organized intercom verification and parcel protocol so residents feel safe even when away."),
                ("CCTV Desk Assistance", "Live monitoring support, alert escalation, and logbook keeping at society security cabins."),
                ("Emergency Response", "First-line handling of fire alarms, lift entrapments, medical emergencies, and evacuation."),
            ],
            industries=["Co-Operative Housing Societies (CHS)", "High-Rise Apartments & Towers", "Gated Villas & Bungalows", "Residential Townships", "Schools & Hostels"],
            faqs=[
                ("How many security guards does a typical Mumbai housing society need?", "Small single-building societies generally deploy 1–2 guards in shifts, while multi-wing complexes and towers require 6–12+ guards with a dedicated supervisor."),
                ("Can you provide night-shift-only security guards?", "Yes. We provide dedicated night-shift-only guarding plans for smaller societies and bungalows looking for overnight vigilance and gate control."),
                ("Are lady security guards available for societies and schools?", "Yes. Trained lady guards are available for family societies, schools, hospitals, clubhouses, and sensitive entry checks."),
                ("What happens if a society guard goes on leave?", "We dispatch a briefed reliever guard from our local Mumbai/Virar pool so the main gate is never unmanned."),
            ],
            default_service="Residential Society Security",
        ),
        dict(
            path="/services/security-services/corporate-office-security/",
            rel_file="services/security-services/corporate-office-security/index.html",
            eyebrow="Commercial & IT Security",
            h1="Corporate & Office Security Guard Services in Mumbai",
            title="Corporate Office Security Guard Services in Mumbai & Maharashtra | Kundal Security",
            description="Professional uniformed corporate security guards, reception access control, lady guards & night watch for Mumbai offices, IT parks, banks, and malls.",
            lead="Protect employees, assets, and visitor impressions with well-groomed corporate guards fluent in reception protocols, access badges, and modern surveillance systems.",
            img="/assets/images/corporate-office-security.webp?v=2",
            img_alt="Uniformed female security officer greeting a visitor at a Mumbai corporate reception",
            intro_heading="Security That Reflects Your Corporate Standards",
            intro_paragraphs=[
                "In corporate offices, business parks, and retail environments, your security desk is the first point of contact for clients and employees. We select articulate, neatly uniformed guards — including female reception officers — trained in ID verification, material pass checks, and calm de-escalation.",
                "Our deployments seamlessly integrate with turnstiles, biometric/RFID doors, CCTV desks, and after-hours IT/data-center access control rules.",
            ],
            duties=[
                ("Reception & Badge Control", "Visitor verification, pass issuance, vendor registration, and escort sign-offs."),
                ("Asset & Material Gate Pass", "Prevent unauthorized removal of laptops, IT hardware, prototypes, and office stock."),
                ("Night-Shift Office Protection", "Round-the-clock guarding for BPOs, IT floors, and late-shift employee safety."),
                ("Lady Security Guards", "Trained female staff for corporate receptions, bag screening, and women-centric floors."),
                ("Fire & Evacuation Readiness", "Mock-drill coordination, fire-extinguisher checks, and emergency assembly guidance."),
                ("Control Room Coordination", "Monitoring CCTV walls, access logs, and intrusion alerts alongside building engineers."),
            ],
            industries=["Corporate Offices & HQs", "IT Parks & BPOs", "Retail Stores & Malls", "Banks & NBFC Branches", "Clinics & Hospitals", "Data Centers"],
            faqs=[
                ("Can you deploy guards for small offices with 10–30 staff?", "Yes. We customize single-guard and dual-shift plans for boutique studios and SME offices as well as large multi-floor campuses."),
                ("Do you supply lady security guards for corporate front desks?", "Yes, lady security officers are available for reception access control, malls, retail exits, and IT office campuses."),
                ("Can guards operate biometric and CCTV access desks?", "Yes. Our corporate guards are trained to follow visitor management apps, RFID access logs, and CCTV alert SOPs."),
            ],
            default_service="Corporate & Office Security",
        ),
        dict(
            path="/services/security-services/industrial-warehouse-security/",
            rel_file="services/security-services/industrial-warehouse-security/index.html",
            eyebrow="Loss Prevention & Logistics",
            h1="Industrial, Factory & Warehouse Security Services",
            title="Industrial & Warehouse Security Guards in Mumbai, Bhiwandi & Pune | Kundal Security",
            description="24/7 industrial security guards for factories, godowns, logistics hubs & MIDC plants across Mumbai, Bhiwandi, Taloja, Thane, and Pune. Loss prevention & material checks.",
            lead="Strict gate control, truck/challan verification, anti-pilferage checks, and perimeter night patrols built for factories, godowns, and high-value logistics yards.",
            img="/assets/images/industrial-warehouse-security.webp?v=2",
            img_alt="Security supervisor inspecting a logistics warehouse loading bay in Maharashtra",
            intro_heading="Tight Control Over Gates, Freight & Perimeter Assets",
            intro_paragraphs=[
                "Manufacturing plants and warehouses face high-value inventory leakage, unauthorized vehicle entries, contractor disputes, and fire hazards. Kundal Integrated Security deploys disciplined industrial guards experienced in weighbridge, inward/outward challan, and labour frisking procedures.",
                "We support key industrial corridors including Bhiwandi, Taloja, Panvel, Vasai, Palghar, Boisar, MIDC Thane, and Pune with field supervisor inspections and CCTV integration.",
            ],
            duties=[
                ("Inward / Outward Gate Control", "Strict verification of delivery challans, e-way documents, seals, and truck entry/exit times."),
                ("Anti-Pilferage & Stock Protection", "Random bag/vehicle checks and loading-bay oversight to prevent theft and shrinkage."),
                ("Labour & Contractor Registers", "Headcount verification, ID badge issuance, and shift handover logging."),
                ("Perimeter Night Patrolling", "Scheduled compound walks covering boundary walls, diesel generators, and storage yards."),
                ("Fire & Hazardous Area Safety", "Vigilance around flammable stores, fire-hydrant readiness, and emergency evacuation support."),
                ("Multi-Guard Supervisor Teams", "Dedicated site officer managing large multi-gate logistics hubs and round-the-clock shifts."),
            ],
            industries=["Logistics Hubs & Godowns", "Manufacturing Plants", "Bhiwandi & Taloja Warehouses", "Chemical & Packaging Units", "Transport Yards", "Wholesale Distribution"],
            faqs=[
                ("Do you provide warehouse security in Bhiwandi, Vasai, and Taloja?", "Yes. We actively deploy industrial guards across Vasai-Virar, Palghar, Bhiwandi, Thane, Taloja, Panvel, and Pune industrial belts."),
                ("Can you combine manpower with CCTV and alarm monitoring?", "Yes. Our hybrid model pairs on-ground guards with IP CCTV cameras, motion alerts, and remote night monitoring."),
                ("Do you provide night-only patrols for closed godowns?", "Yes, we offer dedicated night-shift guarding and perimeter patrol schedules tailored to warehouse operating hours."),
            ],
            default_service="Industrial & Warehouse Security",
            area_note="Bhiwandi, Taloja, Panvel, Vasai, Palghar, Thane, Mumbai & Pune",
        ),
        dict(
            path="/services/security-services/construction-site-security/",
            rel_file="services/security-services/construction-site-security/index.html",
            eyebrow="Project & Site Protection",
            h1="Construction Site Security Services in Mumbai",
            title="Construction Site Security Guards in Mumbai & MMR | Kundal Security",
            description="Prevent theft of steel, cement, copper cables & machinery with 24/7 construction site security guards across Mumbai, Thane, and Vasai-Virar.",
            lead="Protect building materials, heavy equipment, and worker entry points from day one of excavation through final society handover.",
            img="/assets/images/construction-site-security.webp?v=3",
            img_alt="Construction site security guard with helmet and vest checking visitor entries in Mumbai",
            intro_heading="Stop Material Pilferage & Unauthorized Site Access",
            intro_paragraphs=[
                "Active construction sites lose lakhs of rupees each year to untracked scrap removal, diesel theft, copper cable pilferage, and unverified contractor movement. Kundal Integrated Security deploys vigilant guards trained in PPE discipline, material gate passes, and night watch across Mumbai redevelopment and township sites.",
            ],
            duties=[
                ("Material & Scrap Gate Passes", "Log every truck carrying steel, cement, tiles, wiring, tools, and authorized scrap out of the site."),
                ("Worker & Vendor Access Control", "Prevent unauthorized trespassers, verify contractor entry, and track daily muster counts."),
                ("Night Watch & Floodlit Patrols", "Continuous patrols across basements, store rooms, diesel tanks, and open slab levels."),
                ("Safety & PPE Observation", "Support basic helmet/vest compliance at the main gate and alert site engineers to hazards."),
                ("Temporary CCTV Support", "Optional remote-viewed cameras overlooking material yards and entry ramps."),
                ("Phase-Wise Scaling", "Scale guard headcount up during finishing stages and transition smoothly into CHS society guarding."),
            ],
            industries=["Redevelopment Projects", "High-Rise Residential Towers", "Commercial Developments", "Infrastructure Yards", "Equipment Storage Sites"],
            faqs=[
                ("Can you secure a small redevelopment plot in Mumbai?", "Yes. We provide 1–2 guard shifts for smaller redevelopment buildings as well as large multi-gate tower projects with supervisors."),
                ("Can the same team continue as residential guards after handover?", "Yes. Many builders transition seamlessly to our residential CHS security team once residents move in."),
            ],
            default_service="Construction Site Security",
        ),
        dict(
            path="/services/security-services/event-security-crowd-management/",
            rel_file="services/security-services/event-security-crowd-management/index.html",
            eyebrow="Events & VIP Protection",
            h1="Event Security, Bouncers & Crowd Management in Mumbai",
            title="Event Security & Bouncer Services in Mumbai | Kundal Security",
            description="Hire blazer-clad event security officers, bouncers, lady guards & crowd controllers for corporate conferences, exhibitions, weddings & concerts in Mumbai.",
            lead="Keep corporate summits, exhibitions, film shoots, weddings, and public gatherings smooth, safe, and welcoming with disciplined event personnel.",
            img="/assets/images/event-crowd-security.webp?v=3",
            img_alt="Blazer-clad Indian event security officers managing guest entry at a Mumbai conference",
            intro_heading="Discreet, Well-Groomed Control for Every Gathering",
            intro_paragraphs=[
                "Great event security is visible enough to deter disruption yet courteous enough to elevate the guest experience. We provide uniformed guards, dark-blazer hospitality officers, trained bouncers, and lady security guards for single-day and multi-day events across Mumbai and Maharashtra.",
            ],
            duties=[
                ("Guest Entry & Invite Screening", "Manage VIP queues, wristband/QR check-ins, and orderly gate flow without bottlenecks."),
                ("Trained Bouncers & Crowd Control", "Calm, disciplined intervention for concerts, college fests, launches, and crowded venues."),
                ("Lady Security Guards", "Respectful frisking and bag screening for women guests and family events."),
                ("Backstage, Green Room & Asset Watch", "Protect AV equipment, staging, jewellery/cash zones, and restricted crew entrances."),
                ("Parking & Valet Coordination", "Smooth vehicle flow and drop-off zone control at hotels, clubs, and convention halls."),
                ("Rapid Backup & Supervision", "On-site event coordinator with radio/earpiece team communications."),
            ],
            industries=["Corporate Conferences & AGMs", "Exhibitions & Trade Shows", "Weddings & Private Galas", "Concerts & Cultural Events", "Film & Ad Shoots", "Brand Launches"],
            faqs=[
                ("How far in advance should we book event security in Mumbai?", "We recommend booking 5–7 days in advance for large teams, though urgent 24-hour deployments can often be arranged depending on headcount."),
                ("Do you supply both blazer-clad officers and uniformed guards?", "Yes. Choose dark formal blazers for corporate/luxury events, or standard uniforms/high-vis jackets for outdoor exhibitions and parking."),
                ("What is the starting rate for event guards?", "Indicative shift pricing starts from ₹1,800 per guard per shift depending on duration, attire (blazer vs. uniform), and role (guard, bouncer, or supervisor)."),
            ],
            default_service="Event Security & Crowd Control",
        ),
        dict(
            path="/services/surveillance-technology/",
            rel_file="services/surveillance-technology/index.html",
            eyebrow="Surveillance & Access Systems",
            h1="AI-Enabled CCTV Installation, Monitoring & Access Control",
            title="CCTV Installation, AI Monitoring & Access Control in Mumbai | Kundal Security",
            description="HD/IP CCTV installation, 24/7 remote monitoring, biometric & RFID access control, boom barriers, and intruder alarms for Mumbai societies & offices.",
            lead="Combine sharp on-ground guards with smart electronic security — HD IP cameras, remote control-room monitoring, biometric attendance, and automated boom barriers.",
            img="/assets/images/cctv-control-room.webp?v=3",
            img_alt="Modern 24/7 CCTV surveillance control room with multi-screen displays in Mumbai",
            intro_heading="Smarter Visibility With Fewer Blind Spots",
            intro_paragraphs=[
                "Physical manpower alone cannot watch every corridor, basement ramp, and terrace simultaneously. Kundal Integrated Security plans, installs, and monitors electronic surveillance tailored to your building layout — integrating smoothly with our guarding teams and KIS digital platform.",
            ],
            duties=[
                ("HD & IP CCTV Installation", "Indoor dome, outdoor night-vision bullet, PTZ, and Wi-Fi camera setups with clean cabling."),
                ("24/7 Remote Monitoring", "Centralized live-feed oversight with motion alerts and immediate guard escalation."),
                ("Biometric & RFID Access Control", "Fingerprint, face recognition, and card-based entry for offices, server rooms, and staff gates."),
                ("Boom Barriers & Video Door Systems", "Automated society vehicle barriers and intercom verification before entry."),
                ("Intruder & Fire Alarm Systems", "Smoke, heat, and perimeter breach alarms integrated into night-duty SOPs."),
                ("Preventive AMC & Support", "Scheduled camera health checks, NVR recording audits, and rapid fault resolution."),
            ],
            industries=["Housing Societies", "Corporate Offices", "Warehouses & Factories", "Retail Showrooms", "Schools & Hospitals", "Construction Yards"],
            faqs=[
                ("Can you monitor our existing CCTV cameras remotely?", "In most cases yes, provided your DVR/NVR supports IP streaming and stable internet bandwidth. Our technician inspects compatibility during the site survey."),
                ("Do you handle both hardware installation and annual maintenance (AMC)?", "Yes. We provide complete supply, installation, handover training, and ongoing AMC coverage."),
            ],
            default_service="AI CCTV & Access Control",
        ),
        dict(
            path="/services/facility-management-support/",
            rel_file="services/facility-management-support/index.html",
            eyebrow="Integrated Facility Support",
            h1="Facility Management & Housekeeping Services in Mumbai",
            title="Facility Management & Housekeeping Services in Mumbai | Kundal Security",
            description="Professional housekeeping, janitorial teams, waste management, front-desk concierge, and building maintenance staff in Mumbai, Thane & Virar under one vendor.",
            lead="Keep housing societies, commercial lobbies, and offices clean, hygienic, and smoothly maintained with trained housekeeping and technical support teams alongside security.",
            img="/assets/images/facility-management-mumbai.webp?v=3",
            img_alt="Uniformed housekeeping staff cleaning marble lobby floors in a Mumbai commercial building",
            intro_heading="One Accountable Partner for Security & Upkeep",
            intro_paragraphs=[
                "Managing separate contractors for security guards, sweepers, gardeners, and maintenance staff creates coordination gaps and extra paperwork. Kundal Integrated Security lets societies and offices combine guarding and facility management under unified supervision and streamlined monthly billing.",
            ],
            duties=[
                ("Daily Housekeeping & Janitorial", "Lobby, corridor, lift, washroom, glass, and common-area cleaning with checklist supervision."),
                ("Waste Collection & Segregation", "Dry/wet segregation routines compliant with BMC and municipal society norms."),
                ("Gardening & Landscaping Care", "Regular watering, pruning, lawn upkeep, and courtyard tidiness."),
                ("Basic Maintenance Staff", "Support technicians for minor plumbing, electrical, and common-area repairs."),
                ("Front Desk & Concierge", "Courteous reception, mailroom handling, and visitor assistance for premium towers."),
                ("Pest Control Coordination", "Scheduled preventive pest-control drives for basements, garbage rooms, and ducts."),
            ],
            industries=["Housing Societies (CHS)", "Corporate Offices", "Retail & Showrooms", "Hospitals & Clinics", "Educational Campuses", "Industrial Offices"],
            faqs=[
                ("Can we hire housekeeping alone without security guards?", "Yes. Facility management and housekeeping can be contracted standalone or bundled with security guarding for combined supervision savings."),
                ("Do you provide cleaning consumables and equipment?", "We offer both manpower-only contracts and turnkey packages including chemicals, tools, and machines based on your society or office preference."),
            ],
            default_service="Facility Management & Housekeeping",
        ),
    ]
    return [build_service_page(**s) for s in specs]


# ---------------------------------------------------------------------------
# 3. LOCATION PAGES (Hyper-local SEO)
# ---------------------------------------------------------------------------

def build_locations_hub() -> tuple[str, str]:
    crumbs = [("Home", "/"), ("Locations", "/locations/")]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">Maharashtra Coverage</span>
    <h1>Security Guard Services Across Mumbai &amp; Maharashtra</h1>
    <p class="page-hero__lead">Local supervision matters. With offices in Andheri West (Lokhandwala) and Virar West, Kundal Integrated Security supports residential, commercial, and industrial clients across major Maharashtra hubs.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">Dedicated Regional Hubs</span>
      <h2>Choose Your Service Area</h2>
    </div>
    <div class="location-grid">
      {"".join(
          f'<a class="location-card" href="{esc(slug)}"><div><div class="location-card__name">{esc(name)}</div><div class="location-card__meta">{esc(meta)}</div></div><span class="text-link" style="margin-top:0.9rem;font-size:0.84rem;">View Area Details {ARROW_SVG}</span></a>'
          for slug, name, meta in LOCATIONS_DATA
      )}
    </div>

    <div class="clean-panel clean-panel--warm" style="margin-top:2.5rem;">
      <h2 style="font-size:1.45rem;margin-bottom:0.85rem;">Additional Areas Covered on Request</h2>
      <p style="font-size:0.95rem;color:var(--ink-500);">We also deploy guards and industrial teams across surrounding MMR and Maharashtra cities:</p>
      <div class="area-chips">
        {"".join(f'<span class="area-chip">{esc(a)}</span>' for a in [
            "Kandivali", "Dahisar", "Lower Parel",
            "Powai", "Ghatkopar", "Chembur", "Kalyan–Dombivli",
            "Mira Road & Bhayandar", "Vasai", "Nalasopara", "Palghar & Boisar", "Taloja MIDC",
            "Panvel", "Kharghar", "Nashik", "Chhatrapati Sambhajinagar", "Nagpur", "Kolhapur", "Satara"
        ])}
      </div>
    </div>
  </div>
</section>

{render_cta_band()}
"""
    return (
        "locations/index.html",
        render_page(
            path="/locations/",
            title="Security Guard Service Locations in Maharashtra | Kundal Security",
            description="Find PSARA-compliant security guard services across Mumbai, Andheri West, Virar, Vasai, Thane, Bhiwandi, Navi Mumbai, and Pune from Kundal Integrated Security Pvt. Ltd.",
            body_html=body,
            active_nav="locations",
            schemas=[breadcrumb_schema(crumbs)],
        ),
    )


def build_location_page(
    *,
    path: str,
    rel_file: str,
    city: str,
    h1: str,
    title: str,
    description: str,
    lead: str,
    about_paragraphs: list[str],
    areas: list[str],
    office_note: str,
    phone: str,
    phone_href: str,
    faqs: list[tuple[str, str]],
) -> tuple[str, str]:
    crumbs = [("Home", "/"), ("Locations", "/locations/"), (city, path)]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">Local Service Area · {esc(city)}</span>
    <h1>{esc(h1)}</h1>
    <p class="page-hero__lead">{esc(lead)}</p>
    <div class="btn-group">
      <a class="btn btn--primary" href="#quote">Book Free {esc(city)} Site Survey</a>
      <a class="btn btn--outline-light tabular" href="tel:{esc(phone_href)}">Call {esc(phone)}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split">
      <div>
        <span class="eyebrow">Local Presence</span>
        <h2>Trusted Guarding, Surveillance &amp; Facility Support in {esc(city)}</h2>
        <div style="margin-top:0.9rem;">{"".join(f"<p>{esc(p)}</p>" for p in about_paragraphs)}</div>
        <h3 style="margin-top:1.65rem;margin-bottom:0.45rem;">Suburbs &amp; Belts Covered</h3>
        <div class="area-chips">{"".join(f'<span class="area-chip">{esc(a)}</span>' for a in areas)}</div>
        <div class="clean-panel clean-panel--warm" style="margin-top:1.75rem;">
          <h3 style="font-size:1.05rem;margin-bottom:0.4rem;">Serving Office</h3>
          <p style="font-size:0.92rem;margin-bottom:0.45rem;">{esc(office_note)}</p>
          <p style="font-size:0.9rem;margin:0;"><strong>Direct Line:</strong> <a class="tabular" href="tel:{esc(phone_href)}" style="text-decoration:underline;">{esc(phone)}</a> · <strong>Email:</strong> <a href="mailto:{esc(SITE['email_sales'])}" style="text-decoration:underline;">{esc(SITE['email_sales'])}</a></p>
        </div>
      </div>
      <div id="quote">
        {render_client_form("Residential Society Security", compact=True)}
      </div>
    </div>
  </div>
</section>

<section class="section section--warm">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">Available In {esc(city)}</span>
      <h2>Services We Deploy Locally</h2>
    </div>
    {render_service_cards(SERVICES_DATA[:6])}
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">Local FAQs</span>
      <h2>Security Guard FAQs — {esc(city)}</h2>
    </div>
    {render_faqs(faqs)}
  </div>
</section>

{render_cta_band()}
"""
    return (
        rel_file,
        render_page(
            path=path,
            title=title,
            description=description,
            body_html=body,
            active_nav="locations",
            schemas=[
                breadcrumb_schema(crumbs),
                service_schema(f"Security Guard Services in {city}", description, path, city),
                faq_schema(faqs),
            ],
        ),
    )


def build_all_location_pages() -> list[tuple[str, str]]:
    return [
        build_location_page(
            path="/locations/security-services-in-mumbai/",
            rel_file="locations/security-services-in-mumbai/index.html",
            city="Mumbai",
            h1="Security Guard Services in Mumbai — PSARA-Compliant & Verified",
            title="Security Guard Services in Mumbai | PSARA Agency — Kundal Security",
            description="Hire trained, verified security guards in Mumbai for housing societies, offices, construction sites, warehouses & events. Starting from ₹16,500/guard/mo. Andheri West HQ.",
            lead="Serving residential housing societies, corporate offices, malls, events, and industrial units across Mumbai's Western, Central, and Harbour suburbs since 2018.",
            about_paragraphs=[
                "Kundal Integrated Security Pvt. Ltd. operates its Head Office in Lokhandwala Complex, Andheri West, giving Mumbai clients fast on-site risk assessments, regular field-officer supervision, and dependable reliever guards during emergencies or staff leave.",
                "All deployments follow disciplined visitor-verification routines, night-patrol checks, and optional GPS attendance and QR checkpoint scanning via our KIS digital operations platform.",
            ],
            areas=["Andheri West & East", "Lokhandwala Complex", "Bandra & BKC", "Goregaon", "Malad", "Kandivali", "Borivali", "Powai", "Lower Parel", "Dadar", "Santacruz", "Chembur", "Ghatkopar", "Navi Mumbai"],
            office_note=f"Head Office: {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("How much does a security guard cost in Mumbai?", "Indicative monthly rates start from ₹16,500 per guard per month, depending on 8-hour or 12-hour shifts, site type, lady guard need, and compliance specifications. Request a free site survey for an exact quote."),
                ("Do you provide security guards across both Western and Central Mumbai?", "Yes. We cover Western suburbs from Borivali to Colaba, Central/Eastern suburbs including Powai and Ghatkopar, plus Navi Mumbai and Thane."),
                ("Are lady security guards available in Mumbai?", "Yes, trained female security guards are available for offices, schools, hospitals, malls, and residential societies across Mumbai."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-andheri-west/",
            rel_file="locations/security-services-in-andheri-west/index.html",
            city="Andheri West",
            h1="Security Guard Agency in Andheri West, Mumbai",
            title="Security Guard Services in Andheri West | Kundal Security HQ",
            description="Local PSARA-compliant security guard agency headquartered in Lokhandwala Complex, Andheri West, Mumbai. Rapid guard deployment, CHS security, office guards & CCTV support.",
            lead="Our Head Office sits right inside RNA Arcade, Lokhandwala Complex — enabling same-day site surveys, close night supervision, and rapid backup guards across Andheri West.",
            about_paragraphs=[
                "Proximity matters when a night guard calls in sick or a housing society needs an urgent site walkthrough. Because Kundal Integrated Security Pvt. Ltd. is headquartered in Lokhandwala Complex, Andheri West, societies and commercial establishments along Link Road, Veera Desai Road, Versova, Oshiwara, and Four Bungalows receive hands-on supervisor coverage.",
                "We also support film/media studios, boutiques, restaurants, clinics, and commercial towers in Andheri West with uniformed lobby officers, lady guards, event bouncers, and housekeeping teams.",
            ],
            areas=["Lokhandwala Complex", "Oshiwara", "Versova", "Veera Desai Road", "D.N. Nagar", "Four Bungalows", "Seven Bungalows", "New Link Road", "Infiniti Mall Belt", "Andheri East / MIDC", "Jogeshwari West", "Juhu"],
            office_note=f"Head Office (Walk-in / Surveys): {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Where is Kundal Security's Andheri West office located?", "Our Head Office is at R-73, 1st Floor, RNA Arcade, Lokhandwala Complex, Andheri West, Mumbai 400053 — open for scheduled client consultations and site-survey coordination."),
                ("How quickly can you visit a society in Lokhandwala or Versova?", "Same-day or next-morning site assessments are typically available across Andheri West, Oshiwara, Versova, and Juhu."),
                ("Do you provide event bouncers and studio security in Andheri West?", "Yes. We provide uniformed guards, blazer-clad reception officers, lady guards, and bouncers for shoots, launches, and private events in Andheri."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-virar/",
            rel_file="locations/security-services-in-virar/index.html",
            city="Virar & Vasai-Virar",
            h1="Security Guard Services in Virar, Vasai & Nalasopara",
            title="Security Guard Services in Virar, Vasai & Nalasopara | Kundal Security",
            description="Hire verified security guards, CCTV monitoring & housekeeping staff in Virar West/East, Vasai & Nalasopara. Local branch in Rustomjee Global City, Virar West.",
            lead="Dedicated branch presence in Virar West serving large townships, housing societies, schools, hospitals, and Vasai industrial estates with reliable local manpower.",
            about_paragraphs=[
                "With our registered branch office at Vama Paradise, Global City, Rustomjee Global City, Virar West, Vasai-Virar, Kundal Integrated Security Pvt. Ltd. understands the scale and shift needs of Vasai-Virar residential complexes as well as Vasai East manufacturing galas and godowns.",
                "Clients benefit from locally vetted guards who live nearby (lower attrition and punctual shift changeovers), backed by our centralized 24/7 operations line and KIS digital attendance platform.",
            ],
            areas=["Virar West", "Rustomjee Global City", "Virar East", "Bolinj & Agashi", "Arnala", "Nalasopara West & East", "Vasai West", "Vasai East Industrial Belt", "Naigaon", "Palghar", "Boisar"],
            office_note=f"Virar Branch Office: {SITE['branch_address']}",
            phone=SITE["phone_ops"],
            phone_href=SITE["phone_ops_href"],
            faqs=[
                ("Do you serve both housing societies in Virar and factories in Vasai East?", "Yes. We run residential society guarding across Virar/Nalasopara townships and industrial/warehouse guarding across Vasai East and Palghar."),
                ("What is the direct contact number for the Virar office?", "Call or WhatsApp our Virar/operations desk at +91 75063 61967, or sales at +91 98920 77653."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-thane/",
            rel_file="locations/security-services-in-thane/index.html",
            city="Thane & Bhiwandi",
            h1="Security Guard Services in Thane & Bhiwandi Warehouses",
            title="Security Guard Services in Thane & Bhiwandi | Kundal Security",
            description="PSARA-compliant security guards for Thane housing societies, corporate parks & Bhiwandi logistics warehouses/godowns. 24/7 patrolling & CCTV monitoring.",
            lead="From Ghodbunder Road residential towers to high-throughput logistics godowns in Bhiwandi, protect people, freight, and perimeter assets around the clock.",
            about_paragraphs=[
                "Thane combines dense gated residential communities with commercial IT hubs like Wagle Estate, while nearby Bhiwandi is one of India's busiest warehousing corridors. Kundal Integrated Security deploys tailored teams for both — polite, resident-friendly guards for societies and strict challan/anti-pilferage teams for warehouses.",
            ],
            areas=["Thane West", "Ghodbunder Road", "Wagle Estate", "Majiwada & Pokhran", "Hiranandani Estate", "Bhiwandi Warehouses", "Mankoli & Padgha", "Kalyan", "Dombivli", "Mulund Border"],
            office_note=f"Served from our Mumbai HQ & field supervisors: {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide 24/7 warehouse security in Bhiwandi?", "Yes. We deploy multi-shift industrial guards and supervisors trained in truck gate logs, seal verification, and perimeter night patrolling."),
                ("Can you also provide housekeeping for Thane housing societies?", "Yes. Bundle security guarding with daily housekeeping and waste segregation under one monthly contract."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-pune/",
            rel_file="locations/security-services-in-pune/index.html",
            city="Pune",
            h1="Security Guard Services in Pune for Offices, Societies & Factories",
            title="Security Guard Services in Pune | Corporate & Industrial — Kundal Security",
            description="Trained security guards, IT park access control, industrial/MIDC guarding & society security in Pune (Hinjewadi, Baner, Pimpri-Chinchwad, Chakan & Kharadi).",
            lead="Reliable corporate, residential, and MIDC industrial guarding across Pune and Pimpri-Chinchwad with structured onboarding and digital attendance oversight.",
            about_paragraphs=[
                "Kundal Integrated Security supports Pune businesses, housing societies, and industrial facilities requiring consistent SOPs across Maharashtra sites — ideal for multi-city companies wanting one accountable security partner covering both Mumbai and Pune.",
            ],
            areas=["Hinjewadi", "Baner & Balewadi", "Wakad", "Kharadi", "Viman Nagar", "Pimpri-Chinchwad", "Chakan MIDC", "Hadapsar", "Magarpatta", "Koregaon Park"],
            office_note=f"Corporate Contracting Desk: {SITE['hq_address']} (On-site Pune deployment & supervision)",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Can one contract cover our offices in both Mumbai and Pune?", "Yes. Multi-location corporate and warehouse clients can standardize SOPs, billing, and digital attendance reporting across both Mumbai and Pune."),
                ("Do you serve manufacturing plants in Chakan and Pimpri-Chinchwad?", "Yes, subject to headcount and site assessment, we deploy industrial guards and shift supervisors for manufacturing and logistics sites."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-borivali/",
            rel_file="locations/security-services-in-borivali/index.html",
            city="Borivali",
            h1="Security Guard Services in Borivali West & East, Mumbai",
            title="Security Guard Services in Borivali West & East | Kundal Security",
            description="Hire PSARA-licensed security guards in Borivali West & East for housing societies, schools, hospitals & shops. Covers IC Colony, Shimpoli, Gorai, Eksar & Dahisar.",
            lead="Disciplined residential society guards, lady security officers, CCTV monitoring, and housekeeping support across Borivali West, Borivali East, and the Dahisar belt.",
            about_paragraphs=[
                "Borivali is home to thousands of cooperative housing societies, senior-friendly residential complexes, educational campuses, and busy retail corridors along Link Road, SV Road, and the Western Express Highway. Kundal Integrated Security Pvt. Ltd. deploys polite, background-verified guards trained in visitor logs, delivery management, parking discipline, and emergency escalation.",
                "Because our Head Office in Andheri West and branch office in Virar West sit on the same Western Line corridor, Borivali clients benefit from quick site surveys, regular night-check supervision, and reliable reliever guards during leave or emergencies.",
            ],
            areas=["Borivali West", "Borivali East", "IC Colony", "Shimpoli", "Gorai 1, 2 & 3", "Eksar Road", "Magathane", "Nancy Colony", "Devipada", "National Park Belt", "Dahisar West & East", "Kandivali East"],
            office_note=f"Served via Western Line corridor from our Andheri West HQ ({SITE['hq_address']}) & Virar West branch.",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide security guards for housing societies in IC Colony, Shimpoli, and Gorai?", "Yes. We manage gate security, visitor verification, vehicle logs, and night patrolling for cooperative housing societies and gated towers across Borivali West and East."),
                ("Can you deploy both day/night guards and housekeeping staff in Borivali?", "Yes. Societies and commercial buildings can bundle PSARA-compliant security guarding with housekeeping and waste segregation under a single monthly invoice."),
                ("How quickly can you conduct a site survey in Borivali?", "Site surveys in Borivali West, Borivali East, and Dahisar are typically arranged within 24 hours of your call or WhatsApp inquiry."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-malad/",
            rel_file="locations/security-services-in-malad/index.html",
            city="Malad",
            h1="Security Guard Services in Malad West & East — Mindspace & Societies",
            title="Security Guard Services in Malad West & East | Kundal Security",
            description="Verified security guards for Malad housing societies, Mindspace IT offices, retail malls & clinics. Covers Orlem, Evershine Nagar, Marve Road, Chincholi Bunder & Dindoshi.",
            lead="From Mindspace corporate towers and Chincholi Bunder IT offices to residential societies in Orlem and Evershine Nagar, deploy PSARA-licensed teams backed by GPS attendance.",
            about_paragraphs=[
                "Malad mixes high-density corporate campuses like Mindspace and Nirlon-adjacent commercial spaces with large residential townships across Orlem, Evershine Nagar, Jankalyan Nagar, and Malad East. Our uniformed guards are briefed separately for corporate reception etiquette versus residential gate security.",
                "Just minutes north of our Lokhandwala (Andheri West) Head Office, Malad sites receive hands-on supervisor visits, QR checkpoint night patrols, and trained lady security guards for offices, clinics, diagnostic centres, and retail outlets.",
            ],
            areas=["Malad West", "Malad East", "Mindspace IT Park", "Orlem", "Evershine Nagar", "Marve Road", "Chincholi Bunder", "Jankalyan Nagar", "Malwani", "Kurar Village", "Dindoshi", "Kandivali West"],
            office_note=f"Head Office (Nearby Western Suburbs): {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide corporate office and IT park security near Mindspace, Malad?", "Yes. We deploy access-control guards, reception/lobby officers, and lady security guards for offices, BPOs, and commercial buildings in Mindspace and Chincholi Bunder."),
                ("What is the starting monthly rate for security guards in Malad?", "Indicative rates start from ₹16,500 per guard per month for residential sites and vary by 8-hour vs. 12-hour shifts, site risk, and add-on requirements."),
                ("Are reliever guards available on short notice in Malad?", "Yes. Proximity to our Andheri West Head Office helps us arrange backup guards and field-officer checks promptly across Malad West and East."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-goregaon/",
            rel_file="locations/security-services-in-goregaon/index.html",
            city="Goregaon",
            h1="Security Guard & Event Security Services in Goregaon East & West",
            title="Security Guard Services in Goregaon East & West | Kundal Security",
            description="PSARA-licensed security guards in Goregaon for IT parks, housing societies, shoots & exhibitions. Covers NESCO, Nirlon Knowledge Park, Gokuldham, Aarey & Bangur Nagar.",
            lead="Supporting corporate parks, high-rise townships, film/production shoots, and exhibitions across Goregaon East and Goregaon West — just north of our Andheri West HQ.",
            about_paragraphs=[
                "Goregaon is one of Mumbai's busiest commercial, exhibition, and residential hubs — spanning NESCO / Bombay Exhibition Centre, Nirlon Knowledge Park, Oberoi Commerz, Gokuldham, and Bangur Nagar. Kundal Integrated Security Pvt. Ltd. provides multi-shift corporate guarding, residential gate teams, and short-notice event security & crowd management.",
                "Because Goregaon borders Andheri West, our field supervisors can inspect posts quickly, oversee exhibition/shoot shift changeovers, and support high-rise societies along Link Road, SV Road, and the Western Express Highway with verified paperwork and digital attendance tracking.",
            ],
            areas=["Goregaon East", "Goregaon West", "NESCO Exhibition Centre", "Nirlon Knowledge Park", "Gokuldham Colony", "Film City Belt", "Aarey Road", "Bangur Nagar", "Motilal Nagar", "Jawahar Nagar", "Pahadi Goregaon", "Jogeshwari East"],
            office_note=f"Head Office (Adjacent to Goregaon): {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide exhibition and event security near NESCO, Goregaon?", "Yes. We deploy uniformed event guards, lady security officers, and trained crowd-management staff/bouncers for exhibitions, corporate summits, and brand activations at NESCO and nearby venues."),
                ("Can you manage large high-rise societies in Gokuldham and Goregaon West?", "Yes. We handle multi-gate residential societies with shift supervisors, visitor logs, CCTV monitoring support, and optional housekeeping teams."),
                ("Do you offer security for film shoots and studios near Film City?", "Yes. We supply day/shift-based security guards and crowd control for production houses, shoots, and studio premises across Goregaon East."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-navi-mumbai/",
            rel_file="locations/security-services-in-navi-mumbai/index.html",
            city="Navi Mumbai",
            h1="Security Guard Services in Navi Mumbai — Vashi, Airoli, Belapur & Taloja",
            title="Security Guard Services in Navi Mumbai | Vashi, Airoli & MIDC — Kundal Security",
            description="PSARA-licensed security guards in Navi Mumbai for IT parks, housing societies, warehouses & MIDC factories. Covers Vashi, Airoli, Ghansoli, Nerul, Belapur, Kharghar & Taloja.",
            lead="Serving Navi Mumbai's planned residential nodes, Airoli/Mahape IT corridors, CBD Belapur offices, and Taloja/Turbhe industrial belts with verified manpower.",
            about_paragraphs=[
                "Navi Mumbai requires security teams adaptable to wide gated societies, modern IT parks, cold-storage depots, and heavy MIDC manufacturing zones. Kundal Integrated Security Pvt. Ltd. deploys background-verified guards with clear post instructions covering visitor screening, vehicle/material challan checks, and night-perimeter patrolling.",
                "Multi-site organizations operating across Mumbai, Thane, and Navi Mumbai can consolidate security guarding, lady guards, CCTV monitoring, and housekeeping under one Maharashtra-wide PSARA-licensed vendor with consistent reporting.",
            ],
            areas=["Vashi", "Airoli IT Park", "Ghansoli", "Kopar Khairane", "Mahape MIDC", "Turbhe", "Sanpada", "Nerul", "CBD Belapur", "Kharghar", "Panvel", "Taloja MIDC"],
            office_note=f"Corporate Contracting & Supervision Desk: {SITE['hq_address']} (Dedicated Navi Mumbai deployment & field oversight)",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide security guards for IT parks in Airoli and Mahape?", "Yes. We deploy access-control guards, lobby reception officers, and lady security guards for corporate offices and IT/ITeS parks in Airoli, Ghansoli, and Mahape."),
                ("Do you cover industrial factories and godowns in Taloja MIDC and Turbhe?", "Yes. We supply multi-shift industrial security guards and supervisors trained in inward/outward material logs, seal verification, and perimeter patrolling."),
                ("Can housing societies in Vashi, Nerul, Kharghar, and Panvel request a quote?", "Yes. Contact our sales desk at +91 98920 77653 or use our WhatsApp quote form to schedule a free site survey anywhere in Navi Mumbai."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-jogeshwari/",
            rel_file="locations/security-services-in-jogeshwari/index.html",
            city="Jogeshwari",
            h1="Security Guard Services in Jogeshwari West & East, Mumbai",
            title="Security Guard Services in Jogeshwari West & East | Kundal Security",
            description="PSARA-licensed security guards in Jogeshwari West & East for housing societies, JVLR corporate offices, clinics & warehouses. Covers Behram Baug, Meghwadi, WEH & Oshiwara border.",
            lead="Rapidly supervised guarding, CCTV monitoring, and housekeeping for residential societies, JVLR commercial offices, and industrial galas across Jogeshwari West and East.",
            about_paragraphs=[
                "Jogeshwari bridges Andheri and Goregaon along SV Road, the Western Express Highway, and the Jogeshwari–Vikhroli Link Road (JVLR). Kundal Integrated Security Pvt. Ltd. serves cooperative housing societies, commercial buildings, diagnostic centres, schools, and logistics units with background-verified guards and disciplined shift handovers.",
                "Because Jogeshwari sits directly beside our Head Office in Lokhandwala Complex, Andheri West, clients receive fast on-site risk assessments, close night supervision, and prompt reliever guards whenever staff are on leave.",
            ],
            areas=["Jogeshwari West", "Jogeshwari East", "JVLR Corridor", "Behram Baug", "Meghwadi", "Saraswati Baug", "Shyam Nagar", "Majeswadi", "Vaishali Nagar", "Pratap Nagar", "Oshiwara Border", "WEH Commercial Belt"],
            office_note=f"Head Office (Minutes from Jogeshwari): {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide security guards along JVLR and Jogeshwari East offices?", "Yes. We deploy uniformed guards, lobby access-control staff, and lady security officers for offices, business parks, and hospitals along JVLR and the Western Express Highway."),
                ("How quickly can you visit a housing society in Jogeshwari West?", "Same-day or next-day site surveys are usually available since our Head Office is in neighboring Andheri West."),
                ("Do you also supply housekeeping staff in Jogeshwari?", "Yes. Housing societies and offices can combine PSARA-compliant security guarding with housekeeping and waste segregation under one monthly contract."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-juhu/",
            rel_file="locations/security-services-in-juhu/index.html",
            city="Juhu",
            h1="Security Guard & Concierge Services in Juhu, Mumbai",
            title="Security Guard Services in Juhu & JVPD Scheme | Kundal Security",
            description="Trained, discreet security guards in Juhu for luxury bungalows, JVPD societies, boutique hotels, restaurants & private events. Rapid coverage from Andheri West HQ.",
            lead="High-turnout, courteous residential and hospitality security tailored for Juhu Scheme, JVPD, Tara Road, bungalows, boutique hotels, and high-profile venues.",
            about_paragraphs=[
                "Juhu's residential enclaves, celebrity bungalows, boutique hotels, fine-dining venues, and beach-adjacent apartments demand guards who combine alertness with polished guest etiquette. Kundal Integrated Security Pvt. Ltd. deploys sharply uniformed officers and blazer-clad lobby concierges trained in visitor verification, valet coordination, and privacy-respecting gate control.",
                "With our Head Office nearby in Andheri West, Juhu societies, educational institutions, and event hosts benefit from rapid site surveys, close supervisor oversight, and short-notice backup guards or bouncers for private functions.",
            ],
            areas=["Juhu Scheme", "JVPD Scheme", "Juhu Tara Road", "Juhu Beach Belt", "Gulmohar Road", "Ruia Park", "Irla", "Vile Parle West Border", "Juhu Versova Link Road", "Nehru Nagar", "CD Barfiwala Road", "Mithibai College Belt"],
            office_note=f"Head Office (Serving Juhu): {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide discreet bungalow and VIP residence security in Juhu?", "Yes. We deploy background-verified residential guards trained in strict visitor screening, privacy, and 24/7 shift handovers for bungalows and gated societies in Juhu and JVPD Scheme."),
                ("Are blazer-clad lobby officers and lady guards available for Juhu hotels and clubs?", "Yes. We supply well-groomed front-desk security officers, lady guards, and hospitality-trained staff for hotels, restaurants, clinics, and salons."),
                ("Can we book short-term event security or bouncers in Juhu?", "Yes. We provide shift-based event security guards and trained crowd-management teams for private parties, weddings, and brand launches in Juhu."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-bandra/",
            rel_file="locations/security-services-in-bandra/index.html",
            city="Bandra & BKC",
            h1="Security Guard Services in Bandra West, East & BKC, Mumbai",
            title="Security Guard Services in Bandra West, East & BKC | Kundal Security",
            description="PSARA-licensed security guards in Bandra West, Bandra East & BKC for corporate towers, Pali Hill societies, boutiques, restaurants & events.",
            lead="Serving Bandra's corporate headquarters in BKC, residential towers across Pali Hill and Carter Road, and high-street retail along Linking Road and Hill Road.",
            about_paragraphs=[
                "From Grade-A corporate offices in Bandra Kurla Complex (BKC) to heritage bungalows, sea-facing apartments, luxury boutiques, and buzzing cafes in Bandra West, security requires sharp turnout and calm communication. Kundal Integrated Security Pvt. Ltd. deploys verified male and female officers briefed specifically for corporate access control, retail loss prevention, and residential gate management.",
                "Our field supervisors conduct regular post inspections across Bandra West, Bandra East, Khar, and Santacruz — supported by GPS attendance tracking and a 24/7 operations desk for fast reliever deployment.",
            ],
            areas=["Bandra West", "Bandra East", "BKC (Bandra Kurla Complex)", "Pali Hill", "Carter Road", "Bandstand", "Linking Road", "Hill Road", "Turner Road", "Chapel Road", "Khar West", "Santacruz West"],
            office_note=f"Head Office (Western Suburbs Desk): {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide corporate office and reception security in BKC?", "Yes. We deploy uniformed and blazer-clad access-control officers, lady security guards, and shift supervisors for corporate offices and commercial towers in BKC and Bandra East."),
                ("Do you serve retail stores, cafes, and salons on Linking Road and Hill Road?", "Yes. Our guards handle customer welcome, entry screening, delivery logs, and closing-hour safety for high-street retail and hospitality outlets in Bandra West."),
                ("Can housing societies in Pali Hill and Carter Road hire trained guards?", "Yes. Call +91 98920 77653 or request a free site survey online for a tailored residential security proposal."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-versova/",
            rel_file="locations/security-services-in-versova/index.html",
            city="Versova",
            h1="Security Guard Services in Versova, Yari Road & Seven Bungalows",
            title="Security Guard Services in Versova & Yari Road | Kundal Security",
            description="Local PSARA-licensed security guards in Versova, Yari Road & Seven Bungalows for housing societies, media studios, cafes & shoots. Minutes from Andheri West HQ.",
            lead="Neighbourhood-level security supervision for Versova's coastal housing societies, Yari Road residences, Seven Bungalows, production houses, and cafes.",
            about_paragraphs=[
                "Right beside our Head Office in Lokhandwala Complex, Versova is one of our fastest-response zones. Whether you manage a sea-facing cooperative housing society along Versova Beach, a boutique apartment block on Yari Road, or a busy cafe and production studio near Seven Bungalows, our field team can inspect your premises quickly and oversee shift changeovers closely.",
                "All guards undergo background verification, visitor-register training, and clear night-patrol briefings — with optional GPS attendance and QR checkpoint scanning for committee transparency.",
            ],
            areas=["Versova", "Yari Road", "Seven Bungalows", "JP Road", "Panch Marg", "Versova Beach Belt", "Aram Nagar", "Bhardawadi", "Four Bungalows Border", "Model Town", "D.N. Nagar", "Lokhandwala Back Road"],
            office_note=f"Head Office (Immediate Vicinity): {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("How close is your office to Versova and Yari Road?", "Our Head Office at RNA Arcade, Lokhandwala Complex (Andheri West) is just minutes away from Versova, Yari Road, Aram Nagar, and Seven Bungalows."),
                ("Do you provide security for production houses and shoots in Aram Nagar?", "Yes. We deploy uniformed guards, crowd-control staff, and lady security officers for film shoots, casting offices, and post-production studios in Aram Nagar and Versova."),
                ("Are night-patrol guards and housekeeping available for Versova societies?", "Yes. Societies can choose standalone day/night security guards or bundle housekeeping under a single monthly contract."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-oshiwara/",
            rel_file="locations/security-services-in-oshiwara/index.html",
            city="Oshiwara",
            h1="Security Guard Services in Oshiwara, New Link Road & Mega Mall Belt",
            title="Security Guard Services in Oshiwara & New Link Road | Kundal Security",
            description="PSARA-licensed security guards in Oshiwara for high-rise societies, commercial towers, furniture showrooms, studios & malls. Rapid response from Lokhandwala HQ.",
            lead="Dedicated guarding, CCTV monitoring, and facility support for Oshiwara's high-rise residential towers, commercial plazas, studios, and New Link Road showrooms.",
            about_paragraphs=[
                "Oshiwara has grown into a dense mix of gated high-rises, entertainment studios, furniture and lifestyle showrooms, and commercial hubs along New Link Road and the Metro corridor. Kundal Integrated Security Pvt. Ltd. deploys alert, courteous guards trained in multi-gate visitor screening, basement parking control, and material inward/outward logging.",
                "Because Oshiwara directly borders our Lokhandwala Complex Head Office, societies and commercial managers get rapid on-site assessments, hands-on night checks, and dependable backup guards whenever needed.",
            ],
            areas=["Oshiwara", "New Link Road", "Oshiwara Metro Belt", "Mega Mall Corridor", "Oshiwara District Centre (ODC)", "Mhada Colony", "Lokhandwala Complex Border", "Adarsh Nagar", "Samarth Nagar", "Shastri Nagar", "Veera Desai Border", "Patliputra Nagar"],
            office_note=f"Head Office (Adjacent to Oshiwara): {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you serve high-rise societies and towers near Oshiwara Metro and ODC?", "Yes. We manage multi-gate residential societies with shift supervisors, lobby officers, visitor verification, and night patrolling across Oshiwara and ODC."),
                ("Can you deploy guards for showrooms, commercial offices, and studios in Oshiwara?", "Yes. We provide uniformed guards, lady security officers, and housekeeping teams for showrooms, media offices, and production facilities along New Link Road."),
                ("How quickly can we get a site survey and quote in Oshiwara?", "Same-day site surveys are frequently available because Oshiwara borders our Andheri West Head Office."),
            ],
        ),
        build_location_page(
            path="/locations/security-services-in-dadar/",
            rel_file="locations/security-services-in-dadar/index.html",
            city="Dadar",
            h1="Security Guard Services in Dadar West & East — Shivaji Park & Retail",
            title="Security Guard Services in Dadar West & East | Kundal Security",
            description="Verified PSARA-licensed security guards in Dadar West & East for housing societies, Shivaji Park residences, hospitals, clinics, commercial buildings & retail showrooms.",
            lead="Reliable residential society guards, commercial access control, lady security officers, and housekeeping across Dadar West, Dadar East, Shivaji Park, and Matunga.",
            about_paragraphs=[
                "As Central Mumbai's historic residential and commercial crossroads, Dadar combines established cooperative housing societies around Shivaji Park and Hindu Colony with high-footfall retail markets, clinics, banks, and corporate offices near Dadar Station and Prabhadevi. Kundal Integrated Security Pvt. Ltd. deploys calm, experienced guards suited for dense urban premises and visitor-heavy entrances.",
                "All teams operate under active Maharashtra PSARA compliance, structured post instructions, and optional digital GPS attendance tracking — giving society committees and business owners clear monthly accountability.",
            ],
            areas=["Dadar West", "Dadar East", "Shivaji Park", "Hindu Colony", "Parsi Colony", "Ranade Road", "N.C. Kelkar Road", "Prabhadevi", "Matunga West & East", "Mahim", "Sion Border", "Parel Border"],
            office_note=f"Head Office & Central Mumbai Supervision Desk: {SITE['hq_address']}",
            phone=SITE["phone_sales"],
            phone_href=SITE["phone_sales_href"],
            faqs=[
                ("Do you provide security guards for housing societies near Shivaji Park and Hindu Colony?", "Yes. We deploy polite, background-verified guards trained in visitor screening, parking management, and night patrolling for residential societies in Dadar West and East."),
                ("Are lady security guards available for hospitals, clinics, and retail shops in Dadar?", "Yes. We supply trained female security guards for healthcare facilities, diagnostic centres, educational institutes, and busy retail outlets."),
                ("Can Dadar clients request a combined security and housekeeping contract?", "Yes. Societies and commercial buildings can bundle PSARA-compliant security guarding with daily housekeeping under one invoice."),
            ],
        ),
    ]


# ---------------------------------------------------------------------------
# 4. ABOUT PAGE (Zero fake people, zero 0+ counters!)
# ---------------------------------------------------------------------------

def build_about() -> tuple[str, str]:
    crumbs = [("Home", "/"), ("About Us", "/about/")]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <div class="page-hero__grid">
      <div>
        <span class="eyebrow" style="color:var(--brass-500);">About Kundal Integrated Security</span>
        <h1>Built on Discipline, Compliance &amp; Local Accountability</h1>
        <p class="page-hero__lead">Incorporated in May 2018 (formerly Kundal Safety &amp; Home Management Pvt. Ltd., CIN {esc(SITE['cin'])}), Kundal Integrated Security Pvt. Ltd. delivers verified guarding, electronic surveillance, and facility management across Mumbai and Maharashtra.</p>
      </div>
      <div class="page-hero__media">
        <img src="/assets/images/hero-mumbai-security.webp?v=2" alt="Kundal Integrated Security senior officer at a Mumbai corporate entrance" width="1200" height="675">
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split">
      <div>
        <span class="eyebrow">Who We Are</span>
        <h2>Practical Security for Real Mumbai Premises</h2>
        <p style="margin-top:0.9rem;">
          Housing society committees, corporate admins, builders, and warehouse managers all share the same frustration with private security: guards who arrive late, leave posts unattended, or lack basic verification paperwork.
        </p>
        <p>
          We built Kundal Integrated Security Pvt. Ltd. to solve those fundamentals first — locally vetted staff, clear written SOPs, surprise night checks by area officers, and modern digital attendance/patrol tools that give clients transparent proof of service.
        </p>
        <p>
          Today we operate from our Head Office in Lokhandwala Complex, Andheri West, alongside our registered branch office in Rustomjee Global City, Virar West.
        </p>
      </div>
      <div class="clean-panel clean-panel--warm">
        <h3 style="margin-bottom:1rem;">Verified Company Details</h3>
        <ul class="feature-list">
          <li>{CHECK_SVG}<span><strong>Legal Entity:</strong> {esc(SITE['legal_name'])}</span></li>
          <li>{CHECK_SVG}<span><strong>Former Name:</strong> Kundal Safety &amp; Home Management Pvt. Ltd. (same CIN)</span></li>
          <li>{CHECK_SVG}<span><strong>Incorporated:</strong> 17 May 2018 (ROC Mumbai)</span></li>
          <li>{CHECK_SVG}<span><strong>CIN:</strong> <span class="tabular">{esc(SITE['cin'])}</span></span></li>
          <li>{CHECK_SVG}<span><strong>PSARA Licence No.:</strong> <span class="tabular">{esc(SITE['psara_number'])}</span> (Controlling Authority, Maharashtra)</span></li>
          <li>{CHECK_SVG}<span><strong>Licence Validity:</strong> <span class="tabular">{esc(SITE['psara_valid'])}</span> · {esc(SITE['psara_scope'])}</span></li>
          <li>{CHECK_SVG}<span><strong>Anti-Fraud &amp; Verification:</strong> Final digits are masked online to prevent misuse. Full licence number and watermarked copy are shared only via <a href="mailto:contact@kundalsecurity.com" style="text-decoration:underline;">contact@kundalsecurity.com</a> or <a class="tabular" href="tel:+919892077653" style="text-decoration:underline;">+91 98920 77653</a> (original displayed at our Andheri West office).</span></li>
          <li>{CHECK_SVG}<span><strong>Google Rating:</strong> {esc(SITE['google_rating'])} / 5 ({esc(SITE['google_reviews'])} reviews — Andheri West Office)</span></li>
          <li>{CHECK_SVG}<span><strong>Head Office:</strong> {esc(SITE['hq_address'])}</span></li>
          <li>{CHECK_SVG}<span><strong>Branch Office:</strong> {esc(SITE['branch_address'])}</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section--warm">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">Our Operating Standards</span>
      <h2>Six Commitments Every Client Receives</h2>
    </div>
    <div class="grid-3">
      <div class="clean-panel"><h3>1. Identity &amp; Police Checks</h3><p style="margin-top:0.5rem;font-size:0.93rem;">Aadhaar, PAN, current address proof, and police verification documentation maintained before long-term site posting.</p></div>
      <div class="clean-panel"><h3>2. Site-Specific Briefing</h3><p style="margin-top:0.5rem;font-size:0.93rem;">Every guard is briefed on gate rules, emergency contacts, intercom protocols, parking policy, and escalation hierarchy.</p></div>
      <div class="clean-panel"><h3>3. Zero-Sleep Alertness</h3><p style="margin-top:0.5rem;font-size:0.93rem;">Field officers conduct unannounced day and night checks to keep shifts sharp and alert during vulnerable hours.</p></div>
      <div class="clean-panel"><h3>4. Backup Guard Continuity</h3><p style="margin-top:0.5rem;font-size:0.93rem;">Trained relievers on standby ensure critical gates are never left unmanned during sudden illness or leave.</p></div>
      <div class="clean-panel"><h3>5. Clear Monthly Billing</h3><p style="margin-top:0.5rem;font-size:0.93rem;">Transparent written quotations and compliant invoicing tailored to housing society AGM and corporate finance audits.</p></div>
      <div class="clean-panel"><h3>6. Digital Accountability</h3><p style="margin-top:0.5rem;font-size:0.93rem;">Optional GPS check-ins, QR patrol logs, and visitor management software give committees real-time visibility.</p></div>
    </div>
  </div>
</section>

{render_kis_section()}
{render_cta_band()}
"""
    return (
        "about/index.html",
        render_page(
            path="/about/",
            title="About Kundal Integrated Security Pvt. Ltd. | Mumbai Security Agency Since 2018",
            description="Learn about Kundal Integrated Security Pvt. Ltd. (formerly Kundal Safety & Home Management Pvt. Ltd., CIN U74999MH2018PTC309528), our Andheri West HQ, Virar branch & PSARA compliance.",
            body_html=body,
            active_nav="about",
            schemas=[breadcrumb_schema(crumbs)],
        ),
    )


# ---------------------------------------------------------------------------
# 5. BLOG / BUYER GUIDES (High-intent B2B SEO content)
# ---------------------------------------------------------------------------

def build_blog_hub() -> tuple[str, str]:
    crumbs = [("Home", "/"), ("Guides", "/blog/")]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">Buyer Guides &amp; Resources</span>
    <h1>Security Pricing, PSARA Compliance &amp; Society Guides</h1>
    <p class="page-hero__lead">Practical checklists written for Mumbai housing society committees, facility managers, and business owners evaluating private security agencies.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid-2">
      <article class="service-card">
        <a class="service-card__media" href="/blog/security-guard-cost-mumbai/">
          <img src="/assets/images/residential-security-mumbai.webp?v=2" alt="Housing society guard check-in gate representing Mumbai security cost guide" width="600" height="450">
        </a>
        <div class="service-card__body">
          <div class="service-card__cat">Pricing Guide · 2026–2027</div>
          <h3><a href="/blog/security-guard-cost-mumbai/">Security Guard Cost in Mumbai: Monthly Rates, Shifts &amp; Compliance</a></h3>
          <p>Why quotes vary from ₹16,500 to ₹28,000+ per guard, how 8-hour vs. 12-hour shifts affect pricing, and hidden compliance traps committees should check before signing.</p>
          <a class="text-link" href="/blog/security-guard-cost-mumbai/">Read Guide {ARROW_SVG}</a>
        </div>
      </article>

      <article class="service-card">
        <a class="service-card__media" href="/blog/how-to-choose-psara-security-agency-mumbai/">
          <img src="/assets/images/corporate-office-security.webp?v=2" alt="Professional corporate security officer representing PSARA compliance verification checklist" width="600" height="450">
        </a>
        <div class="service-card__body">
          <div class="service-card__cat">Compliance Checklist</div>
          <h3><a href="/blog/how-to-choose-psara-security-agency-mumbai/">How to Verify a PSARA-Licensed Security Agency in Maharashtra</a></h3>
          <p>A 9-point due-diligence checklist covering PSARA licensing, police verification, PF/ESIC records, reliever SLAs, and night supervision standards.</p>
          <a class="text-link" href="/blog/how-to-choose-psara-security-agency-mumbai/">Read Guide {ARROW_SVG}</a>
        </div>
      </article>
    </div>
  </div>
</section>

{render_cta_band()}
"""
    return (
        "blog/index.html",
        render_page(
            path="/blog/",
            title="Security Agency Guides & Mumbai Guard Pricing | Kundal Security",
            description="Practical guides on security guard costs in Mumbai, PSARA agency verification in Maharashtra, and society security best practices.",
            body_html=body,
            active_nav="blog",
            schemas=[breadcrumb_schema(crumbs)],
        ),
    )


def build_article_cost() -> tuple[str, str]:
    path = "/blog/security-guard-cost-mumbai/"
    crumbs = [("Home", "/"), ("Guides", "/blog/"), ("Security Guard Cost in Mumbai", path)]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">Pricing Guide · Updated December 2026</span>
    <h1>Security Guard Cost in Mumbai (2026–2027 Guide)</h1>
    <p class="page-hero__lead">An honest breakdown of monthly guard rates for housing societies, corporate offices, and warehouses — and why the cheapest quote often costs more later.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split" style="align-items:start;grid-template-columns:1.25fr 0.75fr;">
      <article class="prose">
        <p>When a Mumbai housing society or office compares quotations, prices often range dramatically from ₹14,000 to ₹28,000+ per guard per month. Understanding what drives those numbers helps committees pick safe, legally compliant protection rather than underpaid, high-turnover manpower.</p>

        <h2>Indicative Monthly Guard Rates in Mumbai</h2>
        <div class="table-wrap" style="margin:1.25rem 0;">
          <table>
            <thead>
              <tr><th>Guard Role / Site Type</th><th>8-Hour Shift</th><th>12-Hour Shift</th></tr>
            </thead>
            <tbody>
              <tr><td>Residential Society Guard</td><td class="tabular">₹16,500 – ₹19,500</td><td class="tabular">₹20,500 – ₹24,000</td></tr>
              <tr><td>Industrial / Warehouse / Construction</td><td class="tabular">₹17,500 – ₹20,500</td><td class="tabular">₹21,500 – ₹25,500</td></tr>
              <tr><td>Corporate Office / Reception Guard</td><td class="tabular">₹18,500 – ₹22,000</td><td class="tabular">₹23,000 – ₹27,500</td></tr>
              <tr><td>Security Supervisor</td><td class="tabular">₹22,000 – ₹27,000</td><td class="tabular">₹26,000 – ₹32,000</td></tr>
              <tr><td>Event Guard / Bouncer (Daily)</td><td class="tabular">₹1,800 – ₹2,500 / shift</td><td class="tabular">₹2,400 – ₹3,500 / shift</td></tr>
            </tbody>
          </table>
        </div>
        <p style="font-size:0.88rem;color:var(--ink-500);">Note: Ranges are indicative planning figures excluding GST and vary with statutory PF/ESIC/bonus components, uniform kit, and site risk.</p>

        <h2>Five Factors That Change Your Final Quotation</h2>
        <ul>
          <li><strong>8-Hour vs. 12-Hour Shifts:</strong> Three 8-hour shifts keep guards noticeably fresher and eliminate fatigue, though total monthly headcount cost is higher than two 12-hour shifts.</li>
          <li><strong>Statutory Compliance (GST, PF, ESIC, Minimum Wages):</strong> Unusually cheap quotes often skip mandatory deductions or reliever pay, leaving the society exposed to labour disputes and high attrition.</li>
          <li><strong>Lady Security Guards:</strong> Often carry a modest skill/availability differential for daytime reception, schools, hospitals, and women-centric floors.</li>
          <li><strong>Supervision &amp; Relievers:</strong> Confirm whether weekly off relievers and surprise night-patrol checks are built into the quote or billed separately.</li>
          <li><strong>Digital Tools &amp; CCTV:</strong> Adding GPS attendance, QR patrol tags, or remote CCTV monitoring adds a small monthly fee while drastically cutting negligence.</li>
        </ul>

        <h2>How to Avoid Hidden Costs</h2>
        <p>Always ask every agency for a written cost breakup showing: shift hours, reliever provision (4 weekly offs per month), uniform/torch/whistle charges, notice period, GST applicability, and replacement SLA if a guard is absent or unsatisfactory.</p>

        <p><a class="btn btn--primary" href="/#estimator" style="margin-top:0.75rem;">Try Our Interactive Mumbai Cost Estimator</a></p>
      </article>

      <aside>
        {render_client_form("Residential Society Security", compact=True)}
      </aside>
    </div>
  </div>
</section>

{render_cta_band()}
"""
    return (
        "blog/security-guard-cost-mumbai/index.html",
        render_page(
            path=path,
            title="Security Guard Cost in Mumbai (2026–2027 Monthly Rates) | Kundal Security",
            description="Complete guide to security guard charges per month in Mumbai for housing societies, corporate offices, warehouses & events. Compare 8-hr vs 12-hr shifts & compliance.",
            body_html=body,
            active_nav="blog",
            og_type="article",
            schemas=[
                breadcrumb_schema(crumbs),
                {
                    "@context": "https://schema.org",
                    "@type": "Article",
                    "headline": "Security Guard Cost in Mumbai (2026–2027 Guide)",
                    "datePublished": "2026-12-21",
                    "dateModified": "2026-12-21",
                    "author": {"@type": "Organization", "name": SITE["legal_name"]},
                    "publisher": {"@type": "Organization", "name": SITE["legal_name"]},
                    "image": SITE["og_image"],
                },
            ],
        ),
    )


def build_article_psara() -> tuple[str, str]:
    path = "/blog/how-to-choose-psara-security-agency-mumbai/"
    crumbs = [("Home", "/"), ("Guides", "/blog/"), ("PSARA Verification Checklist", path)]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">Compliance Checklist · Maharashtra</span>
    <h1>How to Verify a PSARA-Licensed Security Agency in Maharashtra</h1>
    <p class="page-hero__lead">Before signing an annual security contract for your CHS society or business, run this practical 9-point compliance and reliability check.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split" style="align-items:start;grid-template-columns:1.25fr 0.75fr;">
      <article class="prose">
        <p>Under India's <strong>Private Security Agencies (Regulation) Act, 2005 (PSARA)</strong>, private security agencies operating in Maharashtra must follow state regulatory licensing, character verification, and training standards. Hiring an unlicensed contractor exposes housing societies and employers to legal, safety, and labour risks.</p>

        <h2>The 9-Point Pre-Contract Checklist</h2>
        <ol>
          <li><strong>Verify Legal Entity &amp; CIN:</strong> Check the agency's Private Limited / LLP registration on the Ministry of Corporate Affairs portal and verify how many years it has been active. (For example, {esc(SITE['legal_name'])} was incorporated on 17 May 2018 under CIN {esc(SITE['cin'])}.)</li>
          <li><strong>Request the Maharashtra PSARA License Copy:</strong> Confirm the license is issued for Maharashtra and covers the district/zone where your premises sit, and check validity dates. (For example, {esc(SITE['legal_name'])} holds an active licence ref. <span class="tabular">{esc(SITE['psara_number'])}</span>, masked online to prevent misuse, valid <span class="tabular">{esc(SITE['psara_valid'])}</span> for the {esc(SITE['psara_scope'])}; full copy available on verification and displayed at our Andheri West office.)</li>
          <li><strong>Inspect Physical Office Address:</strong> A genuine local office in Mumbai/MMR signals accountability when issues escalate at night.</li>
          <li><strong>Guard Background &amp; Police Verification:</strong> Ask for sample masked verification folders containing Aadhaar, PAN, local address, and police verification applications/clearances.</li>
          <li><strong>Training &amp; Fire-Safety Orientation:</strong> Confirm guards know basic visitor-register discipline, fire extinguisher classes, emergency numbers, and lift/evacuation SOPs.</li>
          <li><strong>Written Reliever &amp; Night-Check SLA:</strong> Define how quickly a backup guard arrives if someone is absent, and how often a field officer inspects night shifts.</li>
          <li><strong>Digital Proof of Attendance:</strong> Modern agencies offer GPS attendance or QR patrol scanning — eliminating blind trust in paper logbooks.</li>
          <li><strong>Clear Agreement &amp; Notice Clause:</strong> Ensure salary disbursement timelines, GST invoicing, statutory compliance responsibility, and a 30-day exit clause are written down clearly.</li>
          <li><strong>Verify Authentic Local Reviews:</strong> Cross-check the company's live Google Business Profile and speak to a nearby client site in your suburb.</li>
        </ol>

        <h2>Schedule a Transparent Walkthrough</h2>
        <p>Kundal Integrated Security Pvt. Ltd. welcomes pre-contract due diligence from society MC committees and corporate procurement teams. Visit our Andheri West or Virar West office, or invite our area officer for a free site survey.</p>
        <p><a class="btn btn--primary" href="/contact-us/" style="margin-top:0.5rem;">Request Compliance Pack &amp; Quote</a></p>
      </article>

      <aside>
        {render_client_form("Corporate & Office Security", compact=True)}
      </aside>
    </div>
  </div>
</section>

{render_cta_band()}
"""
    return (
        "blog/how-to-choose-psara-security-agency-mumbai/index.html",
        render_page(
            path=path,
            title="How to Verify a PSARA Security Agency in Maharashtra (9-Point Checklist)",
            description="Practical PSARA verification checklist for Mumbai housing societies & businesses: license checks, police verification, CIN, reliever SLAs, and night-supervision rules.",
            body_html=body,
            active_nav="blog",
            og_type="article",
            schemas=[
                breadcrumb_schema(crumbs),
                {
                    "@context": "https://schema.org",
                    "@type": "Article",
                    "headline": "How to Verify a PSARA-Licensed Security Agency in Maharashtra",
                    "datePublished": "2026-12-21",
                    "dateModified": "2026-12-21",
                    "author": {"@type": "Organization", "name": SITE["legal_name"]},
                    "publisher": {"@type": "Organization", "name": SITE["legal_name"]},
                    "image": SITE["og_image"],
                },
            ],
        ),
    )


# ---------------------------------------------------------------------------
# 6. CAREERS / JOBS HUB (Protects existing job SEO, cleanly separated!)
# ---------------------------------------------------------------------------

JOBS_DATA = [
    {
        "slug": "/jobs/security-guards-job/",
        "cat": "guard",
        "title": "Security Guard (Male / Female)",
        "salary": "₹11,500 – ₹25,000 / month",
        "type": "Full Time · Day / Night Shifts",
        "location": "Mumbai (Multiple Sites)",
        "summary": "Gatekeeping, visitor verification, access control, parking coordination & night patrolling across housing societies, offices, retail, and events.",
        "eligibility": ["Age: 21 – 45 years", "Minimum 10th Pass", "Height: 5'6\" & above preferred (Male)", "Physically fit & alert; freshers may apply", "Aadhaar, PAN & Police Verification mandatory"],
        "duties": ["Gatekeeping & visitor register verification", "Access control & scheduled night patrolling", "Parking & vehicle movement management", "Assist with fire safety & emergency handling", "Maintain uniform discipline & courteous behavior"],
    },
    {
        "slug": "/jobs/lady-security-guard-jobs/",
        "cat": "lady",
        "title": "Lady Security Guard",
        "salary": "₹12,500 – ₹24,000 / month",
        "type": "Full Time / Part Time",
        "location": "Mumbai (Societies, Schools, Hospitals, Offices)",
        "summary": "Dedicated women security officers for schools, hospitals, corporate receptions, malls, and family residential societies across Mumbai.",
        "eligibility": ["Age: 21 – 42 years", "Minimum 10th Pass", "Polite communication in Hindi / Marathi / basic English", "Freshers & experienced candidates welcome", "Aadhaar, PAN & Police Verification mandatory"],
        "duties": ["Women visitor/bag screening & reception access control", "Front-desk entry logging for schools, clinics & IT offices", "Monitoring sensitive lobbies & assisting residents/guests", "Coordinating with site supervisor during emergencies"],
    },
    {
        "slug": "/jobs/security-supervisor-jobs/",
        "cat": "supervisor",
        "title": "Security Supervisor",
        "salary": "₹18,000 – ₹28,000 / month",
        "type": "Full Time · Site Management",
        "location": "Mumbai & Vasai-Virar",
        "summary": "Lead guard teams, monitor shift attendance, handle client coordination, brief new deployments, and ensure zero-sleep night discipline.",
        "eligibility": ["Age: 24 – 48 years", "Minimum 12th Pass / Graduate preferred", "2+ years experience in private security supervision", "Comfortable with smartphone attendance/WhatsApp reporting", "Aadhaar, PAN & Police Verification mandatory"],
        "duties": ["Manage duty rosters, shift handovers & reliever coverage", "Inspect guard grooming, alertness & register accuracy", "Coordinate directly with society secretaries / facility admins", "Submit daily attendance & incident reports to operations desk"],
    },
    {
        "slug": "/jobs/housekeeping-jobs/",
        "cat": "housekeeping",
        "title": "Housekeeping & Facility Staff",
        "salary": "₹11,000 – ₹18,000 / month",
        "type": "Full Time · Day Shifts",
        "location": "Mumbai & Vasai-Virar",
        "summary": "Maintain clean, hygienic lobbies, corridors, washrooms, and common areas across housing societies, commercial offices, and industrial premises.",
        "eligibility": ["Age: 18 – 45 years", "Prior housekeeping or cleaning experience preferred", "Reliable, punctual & neat turnout", "Aadhaar & PAN verification required"],
        "duties": ["Daily sweeping, mopping & sanitation of assigned floors", "Washroom upkeep & common-area glass/lift cleaning", "Dry/wet waste collection & segregation routines", "Report plumbing or electrical faults to site supervisor"],
    },
]


def build_jobs_hub() -> tuple[str, str]:
    crumbs = [("Home", "/"), ("Careers & Jobs", "/jobs/")]
    cards = "".join(
        f"""<article class="job-card" data-category="{esc(j['cat'])}">
  <div>
    <h3><a href="{esc(j['slug'])}">{esc(j['title'])}</a></h3>
    <div class="job-card__meta">
      <span><strong>Location:</strong> {esc(j['location'])}</span>
      <span><strong>Type:</strong> {esc(j['type'])}</span>
      <span class="tabular"><strong>Salary:</strong> {esc(j['salary'])}</span>
    </div>
    <p style="font-size:0.92rem;color:var(--ink-500);margin:0.55rem 0 0;max-width:660px;">{esc(j['summary'])}</p>
  </div>
  <div class="btn-group">
    <a class="btn btn--dark btn--sm" href="{esc(j['slug'])}">View &amp; Apply</a>
  </div>
</article>"""
        for j in JOBS_DATA
    )
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">Careers at Kundal Security</span>
    <h1>Security Guard &amp; Housekeeping Job Openings in Mumbai</h1>
    <p class="page-hero__lead">Direct hiring by Kundal Integrated Security Pvt. Ltd. — zero placement fees, uniform provided, overtime allowance, and training growth across Mumbai &amp; Vasai-Virar.</p>
    <div class="btn-group">
      <a class="btn btn--whatsapp" href="https://wa.me/{SITE['phone_sales_wa']}?text=Hello%20HR%2C%20I%20want%20to%20apply%20for%20a%20security%20job." target="_blank" rel="noopener noreferrer">Apply on WhatsApp HR</a>
      <a class="btn btn--outline-light" href="mailto:{esc(SITE['email_hr'])}">Email {esc(SITE['email_hr'])}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="notice-banner" style="margin-bottom:2rem;">
      <div>
        <strong>Are you a Housing Society or Business looking to HIRE guards?</strong>
        <span style="display:block;font-size:0.88rem;color:var(--ink-700);">This page is for job applicants. For client quotations and free site surveys, visit our Services or Contact page.</span>
      </div>
      <a class="btn btn--primary btn--sm" href="/contact-us/">Hire Security Guards</a>
    </div>

    <div class="filter-tabs" role="tablist" aria-label="Filter job categories">
      <button class="filter-tab is-active" type="button" data-filter="all" aria-pressed="true">All Openings (4)</button>
      <button class="filter-tab" type="button" data-filter="guard" aria-pressed="false">Security Guard</button>
      <button class="filter-tab" type="button" data-filter="lady" aria-pressed="false">Lady Security Guard</button>
      <button class="filter-tab" type="button" data-filter="supervisor" aria-pressed="false">Supervisor</button>
      <button class="filter-tab" type="button" data-filter="housekeeping" aria-pressed="false">Housekeeping</button>
    </div>

    <div style="display:grid;gap:1rem;">{cards}</div>
  </div>
</section>
"""
    return (
        "jobs/index.html",
        render_page(
            path="/jobs/",
            title="Security Guard Jobs in Mumbai | Careers — Kundal Integrated Security",
            description="Apply directly for Security Guard, Lady Security Guard, Supervisor & Housekeeping jobs in Mumbai and Virar. Salary ₹11,000–₹28,000/mo. Call/WhatsApp HR: +91 98920 77653.",
            body_html=body,
            active_nav="jobs",
            schemas=[breadcrumb_schema(crumbs)],
        ),
    )


def build_job_detail(j: dict) -> tuple[str, str]:
    crumbs = [("Home", "/"), ("Careers", "/jobs/"), (j["title"], j["slug"])]
    rel = j["slug"].strip("/") + "/index.html"
    job_schema = {
        "@context": "https://schema.org",
        "@type": "JobPosting",
        "title": j["title"],
        "description": j["summary"] + " Duties: " + "; ".join(j["duties"]) + ".",
        "datePosted": "2026-12-01",
        "validThrough": "2027-06-30",
        "employmentType": "FULL_TIME",
        "hiringOrganization": {
            "@type": "Organization",
            "name": SITE["legal_name"],
            "sameAs": SITE["domain"] + "/",
            "logo": SITE["domain"] + "/assets/images/kundal-logo.png?v=3",
        },
        "jobLocation": {
            "@type": "Place",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "R-73, 1st Floor, RNA Arcade, Lokhandwala Complex, Andheri West",
                "addressLocality": "Mumbai",
                "addressRegion": "Maharashtra",
                "postalCode": "400053",
                "addressCountry": "IN",
            },
        },
    }
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">Open Position · Direct Hiring</span>
    <h1>{esc(j['title'])} in Mumbai</h1>
    <p class="page-hero__lead">{esc(j['summary'])}</p>
    <div style="display:flex;flex-wrap:wrap;gap:0.75rem 1.75rem;color:#dde4ee;font-size:0.95rem;">
      <span><strong>Location:</strong> {esc(j['location'])}</span>
      <span><strong>Type:</strong> {esc(j['type'])}</span>
      <span class="tabular"><strong>Salary:</strong> {esc(j['salary'])}</span>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split" style="align-items:start;">
      <div>
        <h2>Key Responsibilities</h2>
        <ul class="feature-list" style="margin:0.85rem 0 1.75rem;">{"".join(f'<li>{CHECK_SVG}<span>{esc(d)}</span></li>' for d in j['duties'])}</ul>
        <h2>Eligibility Criteria</h2>
        <ul class="feature-list" style="margin:0.85rem 0 1.75rem;">{"".join(f'<li>{CHECK_SVG}<span>{esc(e)}</span></li>' for e in j['eligibility'])}</ul>
        <h2>Benefits &amp; Support</h2>
        <ul class="feature-list" style="margin-top:0.85rem;">
          <li>{CHECK_SVG}<span>Uniform provided; overtime allowance applicable as per shift.</span></li>
          <li>{CHECK_SVG}<span>Training and supervisor promotion path for disciplined staff.</span></li>
          <li>{CHECK_SVG}<span>Direct company payroll — no recruitment brokerage fees.</span></li>
        </ul>
      </div>

      <form class="clean-panel" data-inquiry-form="job" aria-label="Apply for job">
        <div class="hp-field" aria-hidden="true"><label>Company website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <h3 style="margin-bottom:0.3rem;">Apply Directly to HR</h3>
        <p style="font-size:0.9rem;color:var(--ink-500);margin-bottom:1.15rem;">Fill in your basic details to send your application to HR on WhatsApp, or email your CV to <a href="mailto:{esc(SITE['email_hr'])}" style="text-decoration:underline;">{esc(SITE['email_hr'])}</a>.</p>
        <input type="hidden" name="position" value="{esc(j['title'])}">
        <div style="display:grid;gap:0.9rem;">
          <div class="field"><label for="j-name">Full Name *</label><input id="j-name" name="name" type="text" required placeholder="Your full name"></div>
          <div class="field"><label for="j-phone">Mobile / WhatsApp Number *</label><input id="j-phone" name="phone" type="tel" required placeholder="+91 98XXX XXXXX"></div>
          <div class="field"><label for="j-loc">Current Area / City *</label><input id="j-loc" name="location" type="text" required placeholder="e.g., Andheri, Malad, Virar, Thane"></div>
          <div class="field"><label for="j-exp">Experience</label><select id="j-exp" name="experience"><option>Fresher (0–1 year)</option><option>1–3 years</option><option>3–5 years</option><option>5+ years</option></select></div>
          <div class="field"><label for="j-notes">Preferred Shift / Notes</label><textarea id="j-notes" name="notes" rows="2" placeholder="Day shift / Night shift / Documents ready"></textarea></div>
          <label class="consent-row" for="j-consent"><input id="j-consent" name="consent" type="checkbox" required><span>I confirm I am 18+ and agree to share these details with HR for recruitment evaluation (<a href="/privacy-policy/">Privacy Notice</a>).</span></label>
          <button class="btn btn--whatsapp" type="submit" style="width:100%;">Send Application via WhatsApp HR</button>
          <div class="form-status" role="status" aria-live="polite"></div>
        </div>
      </form>
    </div>
  </div>
</section>
"""
    return (
        rel,
        render_page(
            path=j["slug"],
            title=f"{j['title']} Jobs in Mumbai ({j['salary']}) | Kundal Security",
            description=f"Hiring {j['title']} in {j['location']}. Salary {j['salary']}. Apply directly with Kundal Integrated Security Pvt. Ltd. HR on WhatsApp +91 98920 77653.",
            body_html=body,
            active_nav="jobs",
            schemas=[breadcrumb_schema(crumbs), job_schema],
        ),
    )


# ---------------------------------------------------------------------------
# 7. CONTACT & LEGAL PAGES
# ---------------------------------------------------------------------------

def build_contact() -> tuple[str, str]:
    crumbs = [("Home", "/"), ("Contact Us", "/contact-us/")]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">24/7 Inquiry &amp; Dispatch</span>
    <h1>Contact Kundal Integrated Security Pvt. Ltd.</h1>
    <p class="page-hero__lead">Separate desks for faster replies — choose <strong>Hire Security Services</strong> for client quotes and site surveys, or <strong>Job Applications</strong> for HR.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split" style="align-items:start;">
      <div>
        <div class="filter-tabs" role="tablist" aria-label="Contact type">
          <button class="filter-tab is-active" type="button" data-contact-tab="client" role="tab" aria-selected="true">Hire Security / Get Quote</button>
          <button class="filter-tab" type="button" data-contact-tab="job" role="tab" aria-selected="false">Apply for a Guard Job</button>
        </div>

        <div data-contact-panel="client">
          {render_client_form("Residential Society Security")}
        </div>

        <div data-contact-panel="job" style="display:none;">
          <form class="clean-panel" data-inquiry-form="job" aria-label="Job application form">
            <div class="hp-field" aria-hidden="true"><label>Company website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
            <h3 style="margin-bottom:0.35rem;">Apply Directly With HR</h3>
            <p style="font-size:0.9rem;color:var(--ink-500);margin-bottom:1.25rem;">Zero brokerage fees. Open roles for Security Guards, Lady Guards, Supervisors &amp; Housekeeping.</p>
            <div style="display:grid;gap:0.9rem;">
              <div class="field"><label for="cj-pos">Position *</label><select id="cj-pos" name="position"><option>Security Guard (Male / Female)</option><option>Lady Security Guard</option><option>Security Supervisor</option><option>Housekeeping Staff</option></select></div>
              <div class="field-row">
                <div class="field"><label for="cj-name">Full Name *</label><input id="cj-name" name="name" type="text" required></div>
                <div class="field"><label for="cj-phone">Mobile Number *</label><input id="cj-phone" name="phone" type="tel" required></div>
              </div>
              <div class="field-row">
                <div class="field"><label for="cj-loc">Preferred Area *</label><input id="cj-loc" name="location" type="text" required placeholder="e.g., Andheri, Virar, Thane"></div>
                <div class="field"><label for="cj-exp">Experience</label><select id="cj-exp" name="experience"><option>Fresher (0–1 yr)</option><option>1–3 yrs</option><option>3–5 yrs</option><option>5+ yrs</option></select></div>
              </div>
              <label class="consent-row" for="cj-consent"><input id="cj-consent" name="consent" type="checkbox" required><span>I confirm I am 18+ and agree to share these details with HR for recruitment evaluation (<a href="/privacy-policy/">Privacy Notice</a>).</span></label>
              <button class="btn btn--whatsapp" type="submit" style="width:100%;">Submit to HR on WhatsApp</button>
              <div class="form-status" role="status" aria-live="polite"></div>
            </div>
          </form>
        </div>
      </div>

      <div style="display:grid;gap:1.25rem;">
        <div class="clean-panel clean-panel--warm">
          <span class="eyebrow">Direct Lines</span>
          <h3 style="margin-bottom:0.85rem;">Speak With Our Team</h3>
          <ul class="feature-list">
            <li>{CHECK_SVG}<span><strong>Sales &amp; Quotes:</strong> <a class="tabular" href="tel:{SITE['phone_sales_href']}" style="text-decoration:underline;">{esc(SITE['phone_sales'])}</a></span></li>
            <li>{CHECK_SVG}<span><strong>Operations &amp; Virar:</strong> <a class="tabular" href="tel:{SITE['phone_ops_href']}" style="text-decoration:underline;">{esc(SITE['phone_ops'])}</a></span></li>
            <li>{CHECK_SVG}<span><strong>Client Email:</strong> <a href="mailto:{esc(SITE['email_sales'])}" style="text-decoration:underline;">{esc(SITE['email_sales'])}</a></span></li>
            <li>{CHECK_SVG}<span><strong>HR / Jobs Email:</strong> <a href="mailto:{esc(SITE['email_hr'])}" style="text-decoration:underline;">{esc(SITE['email_hr'])}</a></span></li>
          </ul>
          <p style="font-size:0.84rem;color:var(--ink-500);margin:1rem 0 0;padding-top:0.85rem;border-top:1px solid var(--border);"><strong>PSARA Verification:</strong> To prevent misuse or impersonation, our full licence number and watermarked copy are provided only through <strong>kundalsecurity.com</strong>, <a href="mailto:contact@kundalsecurity.com" style="text-decoration:underline;">contact@kundalsecurity.com</a>, or <a class="tabular" href="tel:+919892077653" style="text-decoration:underline;">+91 98920 77653</a>.</p>
          <div style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border);">
            <div style="font-family:var(--font-display);font-size:0.78rem;font-weight:700;text-transform:uppercase;letter-spacing:0.08em;color:var(--navy-900);margin-bottom:0.45rem;">Follow Us</div>
            {render_social_links("light")}
          </div>
        </div>

        <div class="clean-panel">
          <span class="eyebrow">Mumbai Head Office</span>
          <h3>Andheri West, Mumbai</h3>
          <p style="margin-top:0.5rem;font-size:0.94rem;">{esc(SITE['hq_address'])}</p>
          <p style="font-size:0.88rem;color:var(--ink-500);margin-bottom:0.9rem;">Mon–Fri: 7:30 AM – 9:30 PM · Sat: 9:00 AM – 9:30 PM · Sun: 10:00 AM – 6:00 PM (24/7 Control Room)</p>
          <a class="text-link" href="https://maps.google.com/?q=RNA+Arcade+Lokhandwala+Complex+Andheri+West+Mumbai+400053" target="_blank" rel="noopener noreferrer">Open in Google Maps {ARROW_SVG}</a>
        </div>

        <div class="clean-panel">
          <span class="eyebrow">Virar Branch Office</span>
          <h3>Rustomjee Global City, Virar West</h3>
          <p style="margin-top:0.5rem;font-size:0.94rem;">{esc(SITE['branch_address'])}</p>
          <a class="text-link" href="https://maps.google.com/?q=Vama+Paradise+Global+City+Rustomjee+Global+City+Virar+West+Vasai-Virar+Maharashtra+401303" target="_blank" rel="noopener noreferrer">Open in Google Maps {ARROW_SVG}</a>
        </div>
      </div>
    </div>
  </div>
</section>
"""
    return (
        "contact-us/index.html",
        render_page(
            path="/contact-us/",
            title="Contact Kundal Integrated Security | Free Site Survey in Mumbai",
            description="Request a free security site survey and quotation in Mumbai, Andheri West, Virar, Thane & Pune. Call +91 98920 77653 or email contact@kundalsecurity.com.",
            body_html=body,
            active_nav="contact",
            schemas=[breadcrumb_schema(crumbs)],
        ),
    )


def build_legal_page(path: str, rel_file: str, heading: str, title: str, paragraphs: list[tuple[str, str]]) -> tuple[str, str]:
    crumbs = [("Home", "/"), (heading, path)]
    content = "".join(f"<h2>{esc(h)}</h2><p>{esc(p)}</p>" for h, p in paragraphs)
    body = f"""
<section class="page-hero">
  <div class="container">{render_breadcrumbs(crumbs)}<h1>{esc(heading)}</h1><p class="page-hero__lead">Last updated: December 22, 2026 · {esc(SITE['legal_name'])}</p></div>
</section>
<section class="section"><div class="container"><article class="prose">{content}</article></div></section>
"""
    return (
        rel_file,
        render_page(path=path, title=title, description=f"{heading} for {SITE['legal_name']} ({SITE['domain']}).", body_html=body, schemas=[breadcrumb_schema(crumbs)]),
    )



def build_privacy_policy() -> tuple[str, str]:
    path = "/privacy-policy/"
    crumbs = [("Home", "/"), ("Privacy Notice", path)]
    body = f"""
<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(crumbs)}
    <span class="eyebrow" style="color:var(--brass-500);">DPDP Act, 2023 &amp; DPDP Rules, 2025 Ready</span>
    <h1>Privacy Notice &amp; Data Protection</h1>
    <p class="page-hero__lead">Last updated: December 23, 2026 · {esc(SITE['legal_name'])} (formerly Kundal Safety &amp; Home Management Pvt. Ltd. · CIN {esc(SITE['cin'])})</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <article class="prose">
      <p>This Privacy Notice explains how <strong>{esc(SITE['legal_name'])}</strong> (&ldquo;Kundal Security&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;) handles personal data when you visit <strong>kundalsecurity.com</strong>, request a security quote, apply for a job, or interact with us as a client. It is structured to align with India&rsquo;s <strong>Digital Personal Data Protection Act, 2023 (DPDP Act)</strong>, the <strong>DPDP Rules, 2025</strong>, and applicable IT Act rules.</p>

      <h2>1. What This Marketing Website Does (and Does Not) Collect</h2>
      <ul>
        <li><strong>Consent-gated Google Analytics &amp; Ads:</strong> We use Google Tag (<code>{esc(SITE['google_tag_id'])}</code>, linked to Google Analytics 4 and Google Ads <code>{esc(SITE['google_ads_id'])}</code>) under <strong>Google Consent Mode v2</strong>. Analytics and advertising cookies are <strong>denied by default</strong> and are only set if you click <strong>Accept</strong>. Prior to consent, ad data redaction stays enabled and only aggregate, cookieless signals may be sent. You can change or withdraw your preference anytime via <strong>Cookie Settings</strong> in the footer.</li>
        <li><strong>No server-side form database:</strong> Quote and job forms on this website prepare a pre-filled <strong>WhatsApp</strong> message (on your device) so you stay in control before pressing Send. We do not silently store typed form entries on our website server.</li>
        <li><strong>Zero-PII event measurement:</strong> When you click quote, call, WhatsApp, or job filter controls, our scripts only send non-personal event metadata (such as event name, service category, shift length, or page path) — never your name, phone number, email address, or typed notes.</li>
      </ul>

      <h2>2. Itemised Data Categories, Purpose &amp; Retention</h2>
      <div class="table-wrap" style="margin:1.25rem 0;">
        <table>
          <thead>
            <tr><th>Category</th><th>Data Shared</th><th>Specific Purpose</th><th>Retention Period</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Client Quotes &amp; Surveys</strong></td>
              <td>Name, phone/WhatsApp, email, society/company name, site area, staffing needs</td>
              <td>Arrange site surveys, send quotations, execute service agreements &amp; billing</td>
              <td>Inquiry only: up to 12 months; Active/past contracts: statutory tax &amp; audit period</td>
            </tr>
            <tr>
              <td><strong>Job Applications (HR)</strong></td>
              <td>Name, mobile, area, experience, shift preference, CV/resume emailed to HR</td>
              <td>Recruitment evaluation, interview scheduling &amp; mandatory background/police verification if hired</td>
              <td>Unselected CVs: 6–12 months (or deleted earlier on request); Hired staff: per labour &amp; PSARA rules</td>
            </tr>
            <tr>
              <td><strong>Client Site Operations (KIS App)</strong></td>
              <td>Visitor logs, resident approvals, guard attendance &amp; patrol scans under client contracts</td>
              <td>Solely to deliver contracted security services on behalf of housing societies &amp; corporate clients (we act as a <em>Data Processor</em>)</td>
              <td>Per client service agreement &amp; applicable legal/safety requirements</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p><strong>Strict separation:</strong> Personal data collected inside client housing societies or corporate premises (such as visitor or resident records) is <strong>never</strong> reused for marketing, advertising, or sold to third parties.</p>

      <h2>3. Third-Party Services You Interact With</h2>
      <ul>
        <li><strong>Google Analytics 4 &amp; Google Ads (Google LLC):</strong> Used to understand traffic sources and measure inquiry clicks, governed by Google Consent Mode v2 (denied by default until accepted). Standard analytics/ad cookies are stored only after consent and cleared when declined via Cookie Settings.</li>
        <li><strong>WhatsApp (Meta):</strong> When you click a WhatsApp button or submit a form that opens <code>wa.me</code>, your message is transmitted under WhatsApp&rsquo;s privacy terms.</li>
        <li><strong>Email &amp; Phone:</strong> Direct emails to <code>{esc(SITE['email_sales'])}</code> or <code>{esc(SITE['email_hr'])}</code> and phone calls are handled on our business communication systems.</li>
        <li><strong>Hosting &amp; Fonts:</strong> This static site is served over HTTPS via Vercel&rsquo;s CDN (which processes standard server security/IP logs) and loads typography from Google Fonts.</li>
      </ul>

      <h2>4. Your Rights as a Data Principal</h2>
      <p>Under the DPDP Act, 2023 (and as applicable during phased enforcement through May 2027), you may request to:</p>
      <ul>
        <li><strong>Access</strong> a summary of the personal data we hold about you and how it is processed.</li>
        <li><strong>Correct or update</strong> inaccurate or incomplete contact details.</li>
        <li><strong>Erase / delete</strong> personal data that is no longer required for legal, contractual, or statutory purposes.</li>
        <li><strong>Withdraw consent</strong> at any time by using <strong>Cookie Settings</strong> in the footer (for analytics/ads cookies) or contacting our Privacy Desk (withdrawal does not affect past lawful processing).</li>
        <li><strong>Nominate</strong> another individual to exercise your rights in the event of death or incapacity.</li>
        <li><strong>Raise a grievance</strong> with us first — and approach the <strong>Data Protection Board of India</strong> if unresolved.</li>
      </ul>

      <h2>5. Children&rsquo;s Data (Under 18)</h2>
      <p>Our website services and job recruitment are intended strictly for adults aged <strong>18 and above</strong>. We do not knowingly collect or process personal data of minors through this website.</p>

      <h2>6. Security Safeguards &amp; Incident Response</h2>
      <p>We serve this website exclusively over encrypted <strong>HTTPS/TLS</strong>, restrict internal access to inquiry emails and HR resumes to authorised staff, and keep sensitive company documents (such as our signed Maharashtra PSARA licence copy) offline rather than publicly downloadable. In the event of any confirmed personal data breach affecting you, we will notify affected individuals and applicable authorities within statutory timelines.</p>

      <h2>7. Grievance Officer / Privacy Desk</h2>
      <div class="clean-panel clean-panel--warm" style="margin-top:0.85rem;">
        <p style="margin-bottom:0.45rem;"><strong>Entity:</strong> {esc(SITE['legal_name'])} (Data Fiduciary)</p>
        <p style="margin-bottom:0.45rem;"><strong>Desk:</strong> Grievance Officer / Privacy Desk</p>
        <p style="margin-bottom:0.45rem;"><strong>Email:</strong> <a href="mailto:{esc(SITE['email_sales'])}" style="text-decoration:underline;">{esc(SITE['email_sales'])}</a> (Subject: <em>&ldquo;Privacy / DPDP Request&rdquo;</em>)</p>
        <p style="margin-bottom:0.45rem;"><strong>Phone:</strong> <a class="tabular" href="tel:{SITE['phone_sales_href']}" style="text-decoration:underline;">{esc(SITE['phone_sales'])}</a></p>
        <p style="margin-bottom:0.45rem;"><strong>Postal Address:</strong> {esc(SITE['hq_address'])}</p>
        <p style="font-size:0.88rem;color:var(--ink-500);margin:0;">Notice summary in Hindi or Marathi is available on request via email.</p>
      </div>
    </article>
  </div>
</section>
"""
    return (
        "privacy-policy/index.html",
        render_page(
            path=path,
            title="Privacy Notice & DPDP Data Protection | Kundal Integrated Security Pvt. Ltd.",
            description="DPDP Act 2023 & DPDP Rules 2025 ready Privacy Notice for Kundal Integrated Security Pvt. Ltd.: consent-gated Google Analytics & Ads, data categories, retention, rights & Grievance Desk.",
            body_html=body,
            schemas=[breadcrumb_schema(crumbs)],
        ),
    )


def build_404() -> tuple[str, str]:
    body = """
<section class="section">
  <div class="container" style="text-align:center;max-width:620px;padding-block:3rem;">
    <span class="eyebrow">Page Not Found (404)</span>
    <h1 style="margin-bottom:0.85rem;">We Couldn't Find That Page</h1>
    <p>The page may have been moved during our site upgrade. Jump straight to our core security services, Mumbai coverage, or open guard jobs.</p>
    <div class="btn-group" style="justify-content:center;margin-top:1.75rem;">
      <a class="btn btn--primary" href="/">Go to Homepage</a>
      <a class="btn btn--outline" href="/services/">Security Services</a>
      <a class="btn btn--outline" href="/jobs/">Careers / Jobs</a>
    </div>
  </div>
</section>
"""
    return (
        "404.html",
        render_page(
            path="/404.html",
            title="Page Not Found | Kundal Integrated Security Pvt. Ltd.",
            description="Page not found on kundalsecurity.com.",
            body_html=body,
        ),
    )


# ---------------------------------------------------------------------------
# SEO & Redirect Configs
# ---------------------------------------------------------------------------

REDIRECTS = [
    # Eliminate duplicate Mumbai blog post competing with location landing page
    ("/security-services-in-mumbai", "/locations/security-services-in-mumbai/"),
    ("/security-services-in-mumbai/", "/locations/security-services-in-mumbai/"),
    # Eliminate duplicate job CPT (/job/* vs /jobs/*)
    ("/job/security-guard", "/jobs/security-guards-job/"),
    ("/job/security-guard/", "/jobs/security-guards-job/"),
    ("/job-category/security-guard", "/jobs/"),
    ("/job-category/security-guard/", "/jobs/"),
    # Clean up old WordPress demo/category URLs
    ("/testimonials", "/about/"),
    ("/testimonials/", "/about/"),
    ("/category/security-services", "/blog/"),
    ("/category/security-services/", "/blog/"),
    ("/services/security-services", "/services/"),
    ("/services/security-services/", "/services/"),
    ("/services/quick-response-support", "/services/"),
    ("/services/quick-response-support/", "/services/"),
    ("/services/surveillance-technology/cctv-installation-monitoring-ai-enabled", "/services/surveillance-technology/"),
    ("/services/surveillance-technology/cctv-installation-monitoring-ai-enabled/", "/services/surveillance-technology/"),
]


def build_all() -> None:
    pages: list[tuple[str, str]] = [
        build_home(),
        build_services_hub(),
        *build_all_service_pages(),
        build_locations_hub(),
        *build_all_location_pages(),
        build_about(),
        build_blog_hub(),
        build_article_cost(),
        build_article_psara(),
        build_jobs_hub(),
        *[build_job_detail(j) for j in JOBS_DATA],
        build_contact(),
        build_privacy_policy(),
        build_legal_page(
            "/terms-of-use/",
            "terms-of-use/index.html",
            "Terms of Use",
            "Terms of Use | Kundal Integrated Security Pvt. Ltd.",
            [
                ("Website Estimates", "Indicative pricing shown in our online estimator and blog guides is provided for budgeting convenience only. Final commercial terms, shift rates, GST, and statutory compliance are governed exclusively by a signed written service agreement."),
                ("Intellectual Property", f"All branding, text, layout, and media published on {SITE['domain']} belong to {SITE['legal_name']} unless otherwise noted."),
                ("Governing Law", "These terms are governed by the laws of India, with jurisdiction in Mumbai, Maharashtra."),
            ],
        ),
        build_404(),
    ]

    for rel_file, content in pages:
        write(rel_file, content)

    # sitemap.xml (exclude 404.html)
    urls = []
    for rel_file, _ in pages:
        if rel_file == "404.html":
            continue
        loc = "/" if rel_file == "index.html" else "/" + rel_file.replace("index.html", "")
        if loc == "/":
            prio = "1.0"
        elif loc.startswith("/services/") or loc.startswith("/locations/"):
            prio = "0.9"
        elif loc.startswith("/blog/") or loc == "/contact-us/":
            prio = "0.8"
        elif loc.startswith("/jobs/"):
            prio = "0.7"
        else:
            prio = "0.6"
        urls.append(
            f"  <url>\n    <loc>{SITE['domain']}{loc}</loc>\n"
            f"    <lastmod>{SITE['today']}</lastmod>\n"
            f"    <priority>{prio}</priority>\n  </url>"
        )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    write("sitemap.xml", sitemap)

    # robots.txt
    robots = (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {SITE['domain']}/sitemap.xml\n"
    )
    write("robots.txt", robots)

    # llms.txt (AI assistant discovery & accurate citation summary)
    svc_lines = "\n".join(
        f"- [{svc['title']}]({SITE['domain']}{svc['slug']}): {svc['short']}"
        for svc in SERVICES_DATA
    )
    loc_lines = "\n".join(
        f"- [{name}]({SITE['domain']}{slug}): {meta}"
        for slug, name, meta in LOCATIONS_DATA
    )
    social_lines = "\n".join(f"- {name}: {url}" for name, url, _ in SOCIALS)
    llms_txt = (
        f"# {SITE['legal_name']}\n\n"
        f"> {SITE['tagline']}. Formerly Kundal Safety & Home Management Pvt. Ltd. (CIN: {SITE['cin']}). "
        f"Operating in Mumbai and Maharashtra since {SITE['founded']}.\n\n"
        "## Verified Compliance & Contact\n"
        f"- Legal Name: {SITE['legal_name']} (formerly Kundal Safety & Home Management Pvt. Ltd.)\n"
        f"- CIN: {SITE['cin']}\n"
        f"- Maharashtra PSARA Licence: {SITE['psara_number']} (valid {SITE['psara_valid']}, {SITE['psara_scope']}; full serial shared privately upon verification)\n"
        f"- Indicative Starting Rate: {SITE['starting_rate']}/guard/month (exact quote after free site survey)\n"
        f"- Head Office: {SITE['hq_address']}\n"
        f"- Virar Branch: {SITE['branch_address']}\n"
        f"- Sales Phone / WhatsApp: {SITE['phone_sales']}\n"
        f"- Operations Phone: {SITE['phone_ops']}\n"
        f"- Sales Email: {SITE['email_sales']}\n"
        f"- HR / Careers Email: {SITE['email_hr']}\n"
        f"- Google Rating: {SITE['google_rating']}/5 ({SITE['google_reviews']} reviews)\n\n"
        "## Security & Facility Services\n"
        f"{svc_lines}\n\n"
        "## Service Locations\n"
        f"{loc_lines}\n\n"
        "## Guides, Careers & Policies\n"
        f"- [Security Guard Cost Guide (Mumbai)]({SITE['domain']}/blog/security-guard-cost-mumbai/)\n"
        f"- [PSARA Verification Checklist]({SITE['domain']}/blog/how-to-choose-psara-security-agency-mumbai/)\n"
        f"- [Careers & Security Guard Jobs]({SITE['domain']}/jobs/)\n"
        f"- [About Company]({SITE['domain']}/about/)\n"
        f"- [Contact & Free Site Survey]({SITE['domain']}/contact-us/)\n"
        f"- [Privacy Notice (DPDP Act 2023 Ready)]({SITE['domain']}/privacy-policy/)\n\n"
        "## Official Social Profiles\n"
        f"{social_lines}\n"
    )
    write("llms.txt", llms_txt)

    # vercel.json (clean URLs, 301 redirects, security + cache headers)
    vercel_cfg = {
        "cleanUrls": False,
        "trailingSlash": True,
        "redirects": [
            {"source": src, "destination": dst, "permanent": True}
            for src, dst in REDIRECTS
        ],
        "headers": [
            {
                "source": "/(.*)",
                "headers": [
                    {"key": "X-Content-Type-Options", "value": "nosniff"},
                    {"key": "X-Frame-Options", "value": "SAMEORIGIN"},
                    {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
                ],
            },
            {
                "source": "/assets/images/(.*)",
                "headers": [
                    {"key": "Cache-Control", "value": "public, max-age=31536000, immutable"},
                ],
            },
            {
                "source": "/assets/(css|js)/(.*)",
                "headers": [
                    {"key": "Cache-Control", "value": "public, max-age=3600, must-revalidate"},
                ],
            },
        ],
    }
    write("vercel.json", json.dumps(vercel_cfg, indent=2) + "\n")

    # _redirects (Netlify / Cloudflare Pages)
    netlify_redirects = "\n".join(f"{src} {dst} 301" for src, dst in REDIRECTS) + "\n"
    write("_redirects", netlify_redirects)

    print(f"Built {len(pages)} HTML pages + sitemap.xml + robots.txt + vercel.json + _redirects")


if __name__ == "__main__":
    build_all()
