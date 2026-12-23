/* ==========================================================================
   Kundal Integrated Security Pvt. Ltd. — Client Interactions
   Progressive enhancement only: all content & SEO text work without JS.
   DPDP-conscious: Google Consent Mode v2 denied by default, zero PII in events.
   ========================================================================== */

(function () {
  "use strict";

  const WHATSAPP_SALES = "919892077653";
  const WHATSAPP_HR = "919892077653";
  const PAGE_PATH = window.location.pathname || "/";
  const CONSENT_KEY = "kis_analytics_consent";

  // 0. Zero-PII conversion tracker.
  //    Forwards non-personal event metadata to Google Tag (gtag / GA4 / Ads),
  //    plus optional Vercel Web Analytics, Plausible, or Umami.
  const track = (eventName, props) => {
    const safeProps = Object.assign({ page: PAGE_PATH }, props || {});
    try {
      if (typeof window.gtag === "function") {
        window.gtag("event", eventName, safeProps);
      }
      if (typeof window.va === "function") {
        window.va("event", { name: eventName, data: safeProps });
      }
      if (typeof window.plausible === "function") {
        window.plausible(eventName, { props: safeProps });
      }
      if (window.umami && typeof window.umami.track === "function") {
        window.umami.track(eventName, safeProps);
      }
      window.dispatchEvent(new CustomEvent("kundal:track", { detail: { event: eventName, props: safeProps } }));
    } catch (_err) {
      // Analytics must never interrupt user actions
    }
  };

  // 1. Sticky header shadow on scroll
  const header = document.querySelector(".site-header");
  if (header) {
    const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 12);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // 2. Mobile drawer navigation
  const menuBtn = document.querySelector(".menu-toggle");
  const drawer = document.querySelector(".mobile-drawer");
  if (menuBtn && drawer) {
    menuBtn.addEventListener("click", () => {
      const open = drawer.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
  }

  // 3. Guard Cost Estimator (Homepage)
  const estForm = document.getElementById("quote-estimator");
  if (estForm) {
    const siteEl = document.getElementById("est-site");
    const guardsEl = document.getElementById("est-guards");
    const shiftEl = document.getElementById("est-shift");
    const ladyEl = document.getElementById("est-lady");
    const cctvEl = document.getElementById("est-cctv");
    const houseEl = document.getElementById("est-housekeeping");
    const rangeOut = document.getElementById("est-range");
    const detailOut = document.getElementById("est-detail");
    const waLink = document.getElementById("est-whatsapp");

    const baseRates = {
      residential: { label: "Housing Society / Residential", r8: 16500, r12: 20500 },
      corporate: { label: "Corporate Office / IT Park", r8: 18500, r12: 23000 },
      industrial: { label: "Factory / Warehouse / Godown", r8: 17500, r12: 21500 },
      construction: { label: "Construction Site", r8: 16500, r12: 20500 },
      event: { label: "Event / Exhibition (per shift day)", r8: 1800, r12: 2400 }
    };

    const formatINR = (num) => "₹" + Math.round(num).toLocaleString("en-IN");
    let estimatorTracked = false;

    const updateEstimate = (isUserAction) => {
      const siteKey = siteEl.value || "residential";
      const cfg = baseRates[siteKey] || baseRates.residential;
      const guards = Math.max(1, Math.min(100, parseInt(guardsEl.value, 10) || 1));
      const shift = shiftEl.value === "8" ? "8" : "12";
      const isEvent = siteKey === "event";
      const base = shift === "8" ? cfg.r8 : cfg.r12;

      let low = base * guards;
      let high = base * 1.18 * guards;
      const addons = [];

      if (ladyEl && ladyEl.checked) {
        low += (isEvent ? 400 : 1200) * Math.min(guards, 4);
        high += (isEvent ? 600 : 2000) * Math.min(guards, 4);
        addons.push("Lady Security Guard(s)");
      }
      if (cctvEl && cctvEl.checked) {
        low += isEvent ? 2500 : 6500;
        high += isEvent ? 4500 : 11000;
        addons.push("CCTV / Remote Monitoring");
      }
      if (houseEl && houseEl.checked) {
        low += isEvent ? 3000 : 14500;
        high += isEvent ? 5500 : 18500;
        addons.push("Housekeeping Support");
      }

      const unit = isEvent ? " / day" : " / month";
      rangeOut.textContent = `${formatINR(low)} – ${formatINR(high)}${unit}`;
      detailOut.textContent = `${guards} ${guards === 1 ? "guard" : "guards"} · ${shift}-hour shift · ${cfg.label}${addons.length ? " · + " + addons.join(", ") : ""}`;

      const msg = [
        "Hello Kundal Integrated Security,",
        "I would like a formal site survey and quotation:",
        `• Site Type: ${cfg.label}`,
        `• Guards Needed: ${guards}`,
        `• Shift Duration: ${shift} hours`,
        addons.length ? `• Add-ons: ${addons.join(", ")}` : null,
        `• Website Estimate: ${rangeOut.textContent}`,
        `• Source Page: ${PAGE_PATH}`
      ].filter(Boolean).join("\n");

      waLink.href = `https://wa.me/${WHATSAPP_SALES}?text=${encodeURIComponent(msg)}`;

      if (isUserAction && !estimatorTracked) {
        estimatorTracked = true;
        track("estimator_used", { site_type: siteKey, shift });
      }
    };

    [siteEl, guardsEl, shiftEl, ladyEl, cctvEl, houseEl].forEach((el) => {
      if (el) el.addEventListener("change", () => updateEstimate(true));
      if (el && el.tagName === "INPUT" && el.type === "number") {
        el.addEventListener("input", () => updateEstimate(true));
      }
    });
    waLink.addEventListener("click", () => {
      track("estimator_whatsapp", { site_type: siteEl.value || "residential", shift: shiftEl.value || "12" });
    });
    updateEstimate(false);
  }

  // 4. Lead / Site Survey Quote Form (Client Inquiries) & HR Job Forms
  document.querySelectorAll("form[data-inquiry-form]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }

      const data = new FormData(form);
      if (String(data.get("website") || "").trim() !== "") {
        return;
      }
      const isJob = form.getAttribute("data-inquiry-form") === "job";
      const lines = isJob
        ? [
            "Hello Kundal Security HR,",
            "I would like to apply for a job opening:",
            `• Position: ${data.get("position") || "Security Guard"}`,
            `• Name: ${data.get("name") || ""}`,
            `• Phone: ${data.get("phone") || ""}`,
            `• Preferred Area: ${data.get("location") || "Mumbai"}`,
            `• Experience: ${data.get("experience") || "Fresher / Experienced"}`,
            data.get("notes") ? `• Notes: ${data.get("notes")}` : null,
            `• Source Page: ${PAGE_PATH}`
          ]
        : [
            "Hello Kundal Integrated Security,",
            "Please arrange a free site survey / quote:",
            `• Name: ${data.get("name") || ""}`,
            `• Phone: ${data.get("phone") || ""}`,
            data.get("company") ? `• Society / Company: ${data.get("company")}` : null,
            `• Service Needed: ${data.get("service") || "Security Guard Services"}`,
            `• Location: ${data.get("location") || "Mumbai"}`,
            data.get("guards") ? `• Approx Guards: ${data.get("guards")}` : null,
            data.get("notes") ? `• Details: ${data.get("notes")}` : null,
            `• Source Page: ${PAGE_PATH}`
          ];

      const phone = isJob ? WHATSAPP_HR : WHATSAPP_SALES;
      const waUrl = `https://wa.me/${phone}?text=${encodeURIComponent(lines.filter(Boolean).join("\n"))}`;

      // Track only non-personal event metadata
      if (isJob) {
        track("job_form_submit", { position: String(data.get("position") || "Security Guard") });
      } else {
        track("quote_form_submit", { service: String(data.get("service") || "Security Guard Services") });
      }

      const status = form.querySelector(".form-status");
      if (status) {
        status.innerHTML = isJob
          ? `Ready to send! <a href="${waUrl}" target="_blank" rel="noopener noreferrer" style="font-weight:700;text-decoration:underline;">Open WhatsApp HR</a> or email your resume to <a href="mailto:hr@kundalsecurity.com" style="font-weight:700;text-decoration:underline;">hr@kundalsecurity.com</a>.`
          : `Quote request prepared! <a href="${waUrl}" target="_blank" rel="noopener noreferrer" style="font-weight:700;text-decoration:underline;">Send on WhatsApp now</a> for the fastest response, or call <a href="tel:+919892077653" style="font-weight:700;text-decoration:underline;">+91 98920 77653</a>.`;
        status.classList.add("is-visible");
      }

      window.open(waUrl, "_blank", "noopener,noreferrer");
    });
  });

  // 5. Job Category Filter Tabs (/jobs/)
  const filterBtns = document.querySelectorAll(".filter-tab[data-filter]");
  const jobCards = document.querySelectorAll(".job-card[data-category]");
  if (filterBtns.length && jobCards.length) {
    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const filter = btn.getAttribute("data-filter");
        filterBtns.forEach((b) => {
          b.classList.toggle("is-active", b === btn);
          b.setAttribute("aria-pressed", String(b === btn));
        });
        jobCards.forEach((card) => {
          const match = filter === "all" || card.getAttribute("data-category") === filter;
          card.style.display = match ? "" : "none";
        });
        track("job_filter_click", { category: filter || "all" });
      });
    });
  }

  // 6. Contact Page Tab Switcher (Hire Security vs. Apply for Job)
  const contactTabs = document.querySelectorAll("[data-contact-tab]");
  if (contactTabs.length) {
    contactTabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        const target = tab.getAttribute("data-contact-tab");
        contactTabs.forEach((t) => {
          const active = t === tab;
          t.classList.toggle("is-active", active);
          t.setAttribute("aria-selected", String(active));
        });
        document.querySelectorAll("[data-contact-panel]").forEach((panel) => {
          panel.style.display = panel.getAttribute("data-contact-panel") === target ? "" : "none";
        });
        track("contact_tab_switch", { tab: target || "client" });
      });
    });
  }

  // 7. Delegated zero-PII outbound conversion tracking (phone / WhatsApp / social)
  document.addEventListener("click", (e) => {
    const link = e.target.closest("a[href]");
    if (!link) return;
    const href = link.getAttribute("href") || "";
    if (href.startsWith("tel:")) {
      track("phone_click", { line: href.includes("7506361967") ? "ops" : "sales" });
    } else if (href.includes("wa.me/") && link.id !== "est-whatsapp") {
      const label = (link.textContent || "").toLowerCase();
      track("whatsapp_click", { desk: label.includes("hr") || PAGE_PATH.startsWith("/jobs") ? "hr" : "sales" });
    } else if (link.classList.contains("social-link")) {
      track("social_click", { network: link.getAttribute("title") || "social" });
    }
  });

  // 8. DPDP Consent Mode v2 Banner & Withdrawal Control
  const banner = document.getElementById("cookie-banner");
  const clearGoogleCookies = () => {
    try {
      const host = window.location.hostname || "";
      const domains = ["", host];
      const parts = host.split(".");
      if (parts.length >= 2) {
        domains.push("." + parts.slice(-2).join("."));
      }
      document.cookie.split(";").forEach((entry) => {
        const name = entry.split("=")[0].trim();
        if (/^(_ga|_gid|_gat|_gcl|_gac)/.test(name)) {
          domains.forEach((d) => {
            const dom = d ? `; domain=${d}` : "";
            document.cookie = `${name}=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/${dom}`;
          });
        }
      });
    } catch (_err) {
      // Ignore cookie clearing errors in restricted environments
    }
  };

  const applyConsent = (choice) => {
    const granted = choice === "granted";
    try {
      localStorage.setItem(CONSENT_KEY, granted ? "granted" : "denied");
    } catch (_err) {}
    if (typeof window.gtag === "function") {
      window.gtag("consent", "update", {
        ad_storage: granted ? "granted" : "denied",
        ad_user_data: granted ? "granted" : "denied",
        ad_personalization: granted ? "granted" : "denied",
        analytics_storage: granted ? "granted" : "denied"
      });
    }
    if (!granted) {
      clearGoogleCookies();
    }
    if (banner) {
      banner.hidden = true;
    }
  };

  if (banner) {
    let saved = null;
    try {
      saved = localStorage.getItem(CONSENT_KEY);
    } catch (_err) {}
    if (saved !== "granted" && saved !== "denied") {
      banner.hidden = false;
    }
    banner.querySelectorAll("[data-consent-choice]").forEach((btn) => {
      btn.addEventListener("click", () => {
        applyConsent(btn.getAttribute("data-consent-choice"));
      });
    });
  }

  document.querySelectorAll("[data-open-consent]").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (!banner) return;
      banner.hidden = false;
      const firstAction = banner.querySelector("[data-consent-choice]");
      if (firstAction) firstAction.focus();
    });
  });
})();
