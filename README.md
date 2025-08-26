# Phishing Sim and User Awareness Training

**Objective:** Demonstrate an end-to-end phishing simulation and user awareness training program that measures baseline risk, delivers targeted coaching, and quantifies improvement with a follow-up simulation.

**Portfolio Summary (use in your site / GitHub):**
> I used a tool like **GoPhish** to design a simulated phishing campaign targeting a **test group of users**. I analyzed the **click-through rate (CTR)** and **credential submit rate**, delivered **targeted training** to users who fell for the simulation, and then ran a **follow-up simulation** to measure improvement. The second campaign showed a significant reduction in CTR and credential submission, and a strong increase in users who reported the phish.

---

## Process

1. **Design**
   - Phishing theme: *Payroll Direct Deposit Update* (common lure aligned to real social engineering tactics).
   - Landing page: corporate-style portal clone with benign credential capture (demo-only).
   - Target group (test lab): 50 fictitious users at the domain `@northbridge.example` (RFC 2606-compliant).

2. **Baseline Simulation (Campaign 1)**
   - Sent: **2025-07-22 10:00:00Z**
   - Users targeted: **50**
   - Results:
     - Click-through (opened + clicked link): **11 / 50 (22%)**
     - Credential submits: **3 / 50 (6%)**
     - Reports to security (reported the email): **6 / 50 (12%)**

3. **Targeted Training**
   - Delivered micro-learning to the 14 impacted users (11 clickers, 3 submitters; overlap handled to reach 14 unique users).
   - Content focused on:
     - Hover-to-discover technique, domain scrutiny, urgency language, mismatched branding, OTP-bypass awareness.
   - Assessment quiz required 80%+ to pass; non-pass required a 1:1 coaching (simulated).

4. **Follow-up Simulation (Campaign 2)**
   - Sent: **2025-08-18 14:00:00Z** (approx. 4 weeks later)
   - Same lure family, varied pretexts.
   - Results:
     - Click-through: **3 / 50 (6%)**
     - Credential submits: **1 / 50 (2%)**
     - Reports to security: **19 / 50 (38%)**

5. **Outcome**
   - CTR improved **from 22% → 6%** (↓ 16 pp).
   - Credential submits improved **from 6% → 2%** (↓ 4 pp).
   - Reporting rate improved **from 12% → 38%** (↑ 26 pp).
   - See: `images/results_overview.svg` and `reports/executive_summary.md`.

---

## Repo Contents

- `campaigns/`
  - `gophish_campaign_c1.json` — Baseline (Campaign 1) object.
  - `gophish_campaign_c2.json` — Follow-up (Campaign 2) object.
- `templates/`
  - `email_template_payroll.html` — Realistic simulated phish template.
  - `landing_page_notice.html` — Safe capture notice page (demo-only).
- `training/`
  - `awareness_module.md` — User awareness training module (micro-learning).
  - `reporting_playbook.md` — How to report suspected phishing.
- `modules/`
  - `quiz.md` — Quick assessment after training (with answer key).
- `data/`
  - `targets_lab_users.csv` — 50 fictitious test users.
  - `campaign1_results.csv` / `campaign2_results.csv` — Aggregates.
  - `raw_events_sample.json` — Sample event logs (sanitized).
  - `summary_metrics.csv` — Roll-up metrics.
- `images/`
  - `results_overview.svg` — Bar chart of CTR / Submits / Reports (before vs after).
- `reports/`
  - `executive_summary.md` — Narrative, metrics, recommendations.
- `scripts/`
  - `generate_summary_md.py` — Regenerates `reports/executive_summary.md` from CSVs.
  - `validate_data.sh` — Sanity checks on CSVs and JSON.
- `.meta/`
  - `CHANGELOG.md`, `version.txt`

---

## Notes

- All identities are **fictitious**, and the domain `northbridge.example` is reserved for documentation use.
- No sensitive personal data, credentials, or real services are used in this demonstration.

