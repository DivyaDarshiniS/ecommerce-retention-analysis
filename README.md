# E-commerce Retention Performance (2024)

**Verification email:** `24ds3000004@ds.study.iitm.ac.in`

**Dataset (2024):**
- Q1: 72.87
- Q2: 67.31
- Q3: 74.92
- Q4: 78.24  
**Average (must be correct): 73.34**  
**Industry target:** 85

## Key Findings
1. **Average retention is 73.34**, which is **11.66 points below** the industry target of 85. That implies a **~15.89% relative lift** needed to meet the benchmark.
2. **Volatility across quarters:** Q2 dips to **67.31** (lowest), followed by recovery in Q3 and Q4. Q4 reaches **78.24**, still **6.76 points** shy of the target.
3. **QoQ changes** show a **sharp decline in Q2**, then **steady recovery** in Q3 and Q4, suggesting that corrective measures or seasonality effects might have played a role.
4. The trend implies growth is possible, but **current trajectory alone** is **unlikely** to hit 85 without **targeted intervention**.

## Business Implications
- **Revenue at risk:** Retention correlates with LTV and CAC efficiency. A gap of 11.66 points potentially suppresses repeat purchase volume and margin structure for FY25.
- **Budget allocation:** Without closing the gap, marketing spend will skew toward expensive acquisition to offset churn, worsening CAC payback.
- **Forecast risk:** Planning that assumes retention uplift without interventions is optimistic. Leadership should provision for **specific retention initiatives** and track lift by cohort.

## Recommendations (Actionable)
The solution direction is to **implement targeted retention campaigns**. Specifically:

1. **Lifecycle & Cohort Targeting**
   - Build **cohort-based** campaigns (acquisition channel × first-product category × AOV tier).
   - Deploy **win-back** journeys for users who were active in Q1 but dormant by Q2.
   - Set guardrails: success metric is **+4–6 points** lift by H1, **+12 points** by year-end.

2. **Personalized Offers & Bundles**
   - **Price-sensitive segments**: testing modest loyalty credits or bundles on replenishable SKUs.
   - **High-AOV segments**: premium access (priority support, early access drops) over discounts.

3. **CX & Friction Reduction**
   - Identify top **drop-off causes** (shipping delays, OOS, return friction). Prioritize fixes that impact the largest cohorts.
   - Introduce **proactive support nudges** post-purchase (ETA updates, return help).

4. **Engagement Cadence Optimization**
   - Triggered messaging (browse abandon, post-view repeats) with **content sequencing** to avoid fatigue.
   - Suppression logic for users with recent negative CSAT/returns to prevent churn triggers.

5. **Retention Analytics & Experimentation**
   - **Weekly** retention scoreboard vs. 85, split by cohorts and campaigns.
   - **A/B test** each campaign with target lift **≥ 1–2 points per test**; roll up cumulative lift to bridge the **11.66-point gap**.
   - Attribute uplift using **difference-in-differences** when global promos run.

## Assumptions to Challenge (Sparring Partner)
- **Single target for all segments:** A flat 85 may be unrealistic for low-frequency categories; consider **category-specific targets**.
- **Discount-first bias:** Overuse can erode margin and teach wait-for-deal behavior; **value props** may yield more durable lift.
- **Quarter effects:** The Q2 dip could be **seasonality or fulfillment issues**; confirm with order mix, shipping SLAs, or incident logs before prescribing offers.

## How to Run
```bash
# (Optional) create virtual env first

pip install -r requirements.txt
python analysis.py
```

This will print KPIs and save figures under `figures/`:

- `figures/retention_trend.png`
- `figures/retention_vs_target.png`

## Files in this PR
- `data/retention_2024.csv`
- `analysis.py` (Python analysis & plots)
- `figures/*.png` (generated)
- `README.md` (this document)
- `requirements.txt`

---

_Prepared for a GitHub Pull Request submission. Last generated: 2025-08-19 17:02:01 UTC_
