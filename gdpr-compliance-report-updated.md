# GDPR & Cookie Compliance Audit — Corrected Report
**Site:** europe.submarine-cables-summit.com  
**Original Audit Date:** April 29, 2026 | **Correction Date:** April 29, 2026  
**Auditor:** Claude (AI) | **Scope:** EU ePrivacy Directive + GDPR Regulation 2016/679  
**Organisation:** IQ International Pte. Ltd (trading as IQ Hub) · Singapore 018960

---

## ⚠️ Correction Notice — Cookie Banner / CMP Finding

The original report incorrectly flagged **Issue 2 (No Cookie Consent Banner)** as ❌ Critical.

**Reason for error:** The audit methodology used a server-side web fetch, which cannot execute JavaScript. CookieYes (and all major CMP platforms) injects the consent banner via a client-side JavaScript snippet — meaning it is invisible to a plain HTTP fetch but fully present for real browsers. The banner was live and active at the time of the audit; the detection method failed, not the implementation.

**Confirmed:** CookieYes (Trial) is active. Cookie banner is live on all pages.

---

## Overall Compliance Snapshot — Corrected

| Site | Privacy Page Indexed? | Terms Page? | Cookie Banner Evidence? | GDPR Legal Ref Correct? | Risk Level |
|:---:|:---:|:---:|:---:|:---:|:---:|
| submarine-cables-summit | ✅ Exists | ⚠️ Linked (error) | ✅ Active (CookieYes Trial) | ⚠️ Partial (no GDPR ref) | 🟠 High |

> Risk remains **High** (not Critical) due to the broken Terms & Conditions page, missing GDPR legal bases, absent EU Representative, and missing retention schedule. These must be addressed regardless of cookie banner status.

---

## ✅ What Is Now Confirmed in Place

| Item | Status | Evidence / Notes |
|:---|:---:|:---|
| Privacy Policy page exists and is accessible | ✅ | Live at /privacy-policy — substantial content present |
| Footer links to Privacy Policy & T&C | ✅ | Both linked in footer on every page |
| Data controller named | ✅ | IQ International Pte. Ltd identified throughout |
| Contact email published | ✅ | info@iq-hub.com and delegates@iq-hub.com accessible |
| Data subject rights described | ✅ | Section 10 covers access, rectify, delete, restrict |
| Cookie reference in Privacy Policy | ✅ | Section 11 references cookies and links to Cookie Policy |
| Children's data excluded | ✅ | Section 3: services not intended for under-16s |
| **Cookie consent banner (CookieYes CMP)** | ✅ | **Active — JS-injected banner confirmed live (Trial version)** |
| Terms & Conditions linked in footer | ⚠️ | Link exists but page returns server error |
| Cookie Policy standalone page | ❌ | No dedicated /cookie-policy page found |
| EU Representative named | ❌ | Not present anywhere in the policy |
| GDPR legal basis stated per activity | ❌ | Not provided — only general descriptions of use |
| Retention periods specified | ❌ | Section 9 is vague — no specific periods given |
| International transfer mechanism named | ❌ | Section 12 acknowledges transfers but names no mechanism |

---

## 🔴 Critical Issues

### ISSUE 1 — Terms & Conditions Page Returns Server Error 🔴 CRITICAL

**URL:** https://www.europe.submarine-cables-summit.com/terms-and-conditions

**What's wrong:** The T&C page is linked in the footer, the FAQ, and the booking form — but returns a server error and cannot be loaded. Any user who clicks "I agree to the Terms and Conditions" on the booking form cannot read what they are agreeing to.

**GDPR Requirement:** Article 13 — terms must be accessible at point of data collection. An inaccessible T&C linked from a consent checkbox is effectively no consent at all.

**Developer Action Items:**
- [ ] Investigate and fix the server error on `/terms-and-conditions` immediately
- [ ] Test the T&C link from the booking form checkbox before re-launching
- [ ] Ensure T&C content includes GDPR-compliant data sharing language (opt-in, not opt-out)

---

### ISSUE 2 — Cookie Consent Banner / CMP — ✅ RESOLVED (CookieYes Active) — Residual Actions Required

**Correction:** CookieYes CMP (Trial version) is confirmed active. The cookie banner is live. This issue is **no longer Critical**. However, the following items must still be verified and completed to achieve full ePrivacy compliance:

**Remaining Action Items:**
- [ ] **Verify Google Consent Mode v2 is configured** in CookieYes — required for GA4 since March 2024. Without this, GA4 data may be unusable and ad conversion tracking will be impaired
- [ ] **Confirm all non-essential scripts are gated behind consent** — Google Analytics, HubSpot tracking, LinkedIn Insight Tag, Facebook Pixel must not fire pre-consent
- [ ] **Verify "Reject All" button is present with equal visual prominence** to "Accept All" — dark patterns (e.g. grey/small Reject button) are an enforcement priority for EU DPAs
- [ ] **Verify consent logging is active** — CookieYes must log timestamp, banner version, and user identifier for each consent record (required to demonstrate compliance under Article 7(1))
- [ ] **Add persistent "Cookie Settings" link in the site footer** — users must be able to withdraw or change consent at any time
- [ ] **Add a standalone `/cookie-policy` page** with a full cookie inventory (name, provider, purpose, expiry, category). Section 11 of the Privacy Policy is not sufficient on its own
- [ ] **Trial version notice:** Plan for upgrade to a paid CookieYes plan before the trial expires — a lapsed CMP is equivalent to no CMP under ePrivacy enforcement

---

### ISSUE 3 — Registration Form — No Privacy Notice or Opt-In Consent at Point of Data Collection 🔴 CRITICAL

**URL:** https://www.europe.submarine-cables-summit.com/booking-form

**What's found:** The booking form collects company name, address, country, city, postal code, and delegate details. The form contains only a Terms & Conditions checkbox — no privacy notice is shown at the point of submission, and the T&C link on that checkbox is broken (server error).

**Subscribe form:** The FAQ and booking pages include a newsletter subscribe box with implied consent text — not an explicit opt-in checkbox.

**GDPR Requirement:** Article 13 — privacy notice required at point of collection. Article 7 — consent must be freely given, specific, informed, and unambiguous (not pre-ticked or implied).

**Developer Action Items:**
- [ ] Add an inline privacy notice below the booking form: *"By submitting, your data will be processed by IQ International Pte. Ltd — see our [Privacy Policy]"*
- [ ] Fix the broken T&C link on the booking form checkbox
- [ ] Replace the subscribe form implied consent text with an explicit unchecked opt-in checkbox
- [ ] Separate marketing consent from T&C acceptance — they are distinct legal acts
- [ ] Ensure the privacy policy link is visible and clickable adjacent to the form submit button

---

## 🟠 High Priority Issues

### ISSUE 4 — Privacy Policy — No GDPR Legal Basis Stated for Processing Activities 🟠 HIGH

**What's found:** The Privacy Policy (Section 4) lists how data is used but does not cite the legal basis for processing under GDPR Article 6 (e.g., consent, legitimate interest, contract performance, legal obligation) for each activity.

**GDPR Requirement:** Article 13(1)(c) — the legal basis for processing must be disclosed in the privacy notice.

**Developer Action Items:**
- [ ] Add a processing activities table to the Privacy Policy mapping each use of data to its Article 6 legal basis
- [ ] Specifically address: event registration (contract), marketing emails (consent or legitimate interest), third-party sharing (consent), legal compliance (legal obligation)
- [ ] Where legitimate interest is relied upon, add a Legitimate Interest Assessment (LIA) summary

---

### ISSUE 5 — No EU Representative Appointed or Disclosed (GDPR Article 27) 🟠 HIGH

**What's found:** IQ International Pte. Ltd is based in Singapore — a non-EU/EEA country. The Privacy Policy makes no mention of an EU Representative.

**GDPR Requirement:** Article 27 — organisations outside the EU/EEA that systematically offer goods/services to EU residents must appoint a named EU Representative.

**Developer Action Items:**
- [ ] Appoint an EU Representative (a named person or organisation in an EU member state)
- [ ] Add EU Representative name, address, and contact email to the Privacy Policy
- [ ] Add to footer: *"EU Representative: [Name], [Address], [Email]"*

---

### ISSUE 6 — No International Data Transfer Mechanism Disclosed 🟠 HIGH

**What's found:** Privacy Policy Section 12 acknowledges international transfers but names no legal mechanism. Singapore does not have an EU adequacy decision.

**GDPR Requirement:** GDPR Chapter V — transfers to third countries require an adequacy decision, Standard Contractual Clauses (SCCs), or Binding Corporate Rules.

**Developer Action Items:**
- [ ] Add a dedicated 'International Transfers' section to the Privacy Policy
- [ ] Name Singapore as the primary destination and state the legal mechanism (SCCs Module 2 recommended)
- [ ] Execute SCCs with IQ International Pte. Ltd's Singapore entity
- [ ] List all sub-processors (AWS, Google, HubSpot, etc.) and their transfer mechanisms

---

### ISSUE 7 — No Specific Data Retention Periods Disclosed 🟠 HIGH

**What's found:** Privacy Policy Section 9 states data is retained "for as long as necessary" — no specific periods for any data category.

**GDPR Requirement:** Article 13(2)(a) — retention period or the criteria used to determine that period must be disclosed.

**Developer Action Items:**
- [ ] Define retention periods per data category: attendee data (3 years post-event), marketing consent (until withdrawal + 1 year), financial records (7 years legal compliance)
- [ ] Add a Retention Schedule table to the Privacy Policy
- [ ] Implement automated deletion workflows aligned to the stated retention periods

---

## 🟡 Medium Priority Issues

### ISSUE 8 — Third-Party Data Sharing — Explicit Opt-In Not Confirmed on Live Forms 🟡 MEDIUM

**What's found:** The Privacy Policy (Section 14) describes sharing with sponsors and partners. The booking form has no explicit opt-in for third-party marketing data sharing.

**Developer Action Items:**
- [ ] Add a separate, unchecked opt-in checkbox to the booking form: *"I consent to my data being shared with IQ Hub event sponsors and partners for marketing purposes"*
- [ ] Update T&Cs and Privacy Policy to reflect opt-in model for third-party sharing
- [ ] Implement consent logging: timestamp, IP, form version, checkbox state

---

### ISSUE 9 — No Data Processing Agreements (DPAs) with External Partners Confirmed 🟡 MEDIUM

**What's found:** Section 14 lists third parties receiving attendee data, but no sub-processor list or DPA confirmation is provided.

**Developer Action Items:**
- [ ] Create a complete sub-processor register
- [ ] Execute GDPR-compliant DPAs with each processor
- [ ] Publish a sub-processor list in the Privacy Policy or as a linked annex

---

### ISSUE 10 — Privacy Policy Last Updated January 2024 — Needs Review 🟡 MEDIUM

**Recommendation:** Review annually or when material changes occur (new vendors, new processing, regulatory changes).

**Developer Action Items:**
- [ ] Schedule annual privacy policy review
- [ ] Update to reflect current processing activities, legal bases, retention periods, and sub-processors
- [ ] Add Google Consent Mode v2 and CookieYes to the cookie section
- [ ] Update the 'last updated' date and notify existing subscribers of material changes

---

## Corrected Fix Priority for Developers

### Immediate — Fix Before Next Booking
1. Fix the `/terms-and-conditions` server error — booking form T&C checkbox links here
2. Add privacy notice text to the booking form at point of data submission
3. ~~Implement cookie consent banner (CMP)~~ — **Done: CookieYes active**
4. Configure Google Consent Mode v2 in CookieYes
5. Verify all non-essential scripts are gated behind CookieYes consent
6. Add Cookie Settings link to site footer

### Short-Term — Within 2 Weeks
- Add EU Representative details to Privacy Policy and footer
- Add GDPR legal bases table to Privacy Policy (Article 6 per processing activity)
- Add specific data retention periods per data category
- Name the international data transfer mechanism (SCCs) in Privacy Policy Section 12
- Add standalone `/cookie-policy` page with full cookie inventory
- Upgrade CookieYes from Trial to a paid plan before trial expiry

### Medium-Term — Within 30 Days
- Add explicit opt-in checkbox for third-party marketing data sharing on registration form
- Execute DPAs with all sub-processors listed in Privacy Policy Section 14
- Update Privacy Policy 'last updated' date and review for 2024–2026 regulatory changes

---

## Audit Methodology Note

The original April 29, 2026 audit used a **server-side HTTP fetch** to inspect pages. This method **cannot execute JavaScript** and therefore cannot detect any CMP platform (CookieYes, Cookiebot, OneTrust, etc.) that injects its banner via a `<script>` tag. The "No Cookie Banner" finding was a false negative caused by this limitation, not by an absent banner.

For future audits, cookie banner detection must be performed using a **headless browser** (Playwright, Puppeteer) or a dedicated scanner (Cookiebot Scanner, OneTrust Assessment) that fully renders JavaScript before checking for CMP presence.

---

*Corrected Report — Internal Use Only*  
*Correction prepared: April 29, 2026*
