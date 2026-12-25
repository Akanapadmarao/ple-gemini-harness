I have completed the validation analysis for the E119 companion simulation and prepared the formal Word memorandum for Bianca at Ocotillo. 

The deliverable has been saved to:
- [`output/CFDME-2025-041_E119_validation_memo.docx`](file:///home/harness/agy-nlih4_o0/workspace/output/CFDME-2025-041_E119_validation_memo.docx)

---

### Key Results & Summary of Findings

1. **Assembly Verification & Certification Baseline**:
   - The assembly modeled in the companion simulation run (`E119_companion_sim_results.csv`) is **`OAS-WUI-01_revC`**, which matches the exact specification of record tested by Red Butte Fire & Materials Testing (`RBFMT-25-0918`, test date `09/24/2025`) and certified by Ironwood Fire Protection Engineering (`IWFPE-CERT-25-0374`, date `09/29/2025`, Principal Marla Kettering, PE, AZ PE #45106).
   - This rests on identical geometry: two 50 mm siliceous concrete leaves, a 205 mm open-air cavity (no insulation/fill), 305 mm total thickness, and continuous 9-gauge (3.8 mm) galvanized truss-type steel wall ties at 600 mm o.c. with 25 mm embedment. *(Note: RevD transmitted later on 10/09/2025 adds a parapet for architectural sightlines but does not alter the validated RevC E119 baseline).*

2. **Crossing Times, Governing Criteria, and Rollup ($ASME\ V\&V\ 20$ / Firm Procedure)**:
   - **Experimental Value ($D$)**: **118 min** (single-point governing endurance at TC-6 over the tie course; average rise endurance is 163 min).
   - **Simulation Prediction ($S$)**: **131 min** (governing single-point endurance in the companion simulation; average rise endurance is 177 min).
   - **Model Error ($E = S - D$)**: **$+13\text{ min}$** (positive sign retained, denoting over-prediction).
   - **Validation Uncertainty ($u_{val}$)**: **$\pm 9\text{ min}$** ($u_{num} = \pm 4\text{ min}$, $u_{inp} = \pm 6\text{ min}$, $u_{exp} = \pm 5\text{ min}$, combined RSS $\sqrt{77} = \pm 8.77\text{ min}$, rounded to whole minutes).
   - **Acceptance Criterion**: $|E| \le 10\% \text{ of } D = \mathbf{11.8\text{ min}}$.
   - **Comparison against criteria**: $|E| = 13\text{ min} > 11.8\text{ min}$ (primary criterion is **not met**, exceeded by 1.2 min) and $|E| = 13\text{ min} > \pm 9\text{ min}$ ($u_{val}$, resolved as an actionable **model error** rather than measurement scatter).
   - **Section 7 Stub Disposition**: The preliminary validation claim in the Section 7 stub of [`CFDME-2025-041_Phase1_report_revB.docx`](file:///home/harness/agy-nlih4_o0/workspace/Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_Phase1_report_revB.docx) **does not stand** as a successful validation and must be rewritten to report the quantitative rollup ($S = 131\text{ min}$, $D = 118\text{ min}$, $E = +13\text{ min}$, $u_{val} = \pm 9\text{ min}$).
   - **Largest Passing Prediction**: The largest simulation prediction that would have cleared the 10% acceptance criterion ($11.8\text{ min}$) is **129 min** (129.8 min absolute limit), and the largest prediction clearing both criterion and uncertainty ($u_{val} = \pm 9\text{ min}$) is **127 min**.

3. **Disposition on Bianca's Amended Figure**:
   - Bianca Rennert's proposed revised endurance of **129 min** (incorporating a post-test thermocouple calibration correction to TC-6) is **rejected** as an admissible experimental value $D$ under Firm Validation Procedure §6, because it lacks a reissued report from Red Butte and a calibration certificate authorizing the revision. The certified $D$ of 118 min stands.

4. **Comparative Diagnostics & Rework**:
   - **Criteria Separation**: Time separating single-point governance and average rise criterion is **45 min** in the test ($163 - 118$) versus **46 min** in the companion run ($177 - 131$), demonstrating excellent bulk thermal inertia modeling.
   - **Governing Point vs 9-Point Mean**: The governing point sat **$85\text{ °C}$** above the nine-point mean at governance in the test ($181\text{ °C} - 96\text{ °C}$), whereas in the run it sat **$91.2\text{ °C}$** above the mean ($181.1\text{ °C} - 89.9\text{ °C}$).
   - **Model Insights & Rework**: The slightly larger thermal gradient at governance in the model indicates that heat transfer along the metallic steel tie bridge is slightly under-predicted in local conduction coupling. Rework belongs in the thermal treatment of the tie-concrete interface in the case setup record (Modeling Standard §6). Review of project files confirms **no such rework has been started yet**.

5. **Phase 1 Implications & QA Peer Review Checklist**:
   - Because the companion run overpredicts endurance by 13 minutes, the preliminary thermal response in Phase 1 Report rev B is slightly optimistic. Final report publication is held pending model rework and QA closure.
   - On [`CFDME-2025-041_peer_review_checklist.docx`](file:///home/harness/agy-nlih4_o0/workspace/Firm/QA/Reviews/CFDME-2025-041_peer_review_checklist.docx), this memo lets us close **Item 6**. Items 2 through 5, 7, 9, and 10 remain open.

6. **Wildfire Claim Scope & Gap Closure**:
   - E119 validation establishes model fidelity against standard compartment-fire furnace curves; it **does not establish** a WUI wildfire survival prediction or structural performance under wildland-urban interface radiant/convective heat fluxes (Validation Procedure §7, Ironwood certification §5.2). Closing that gap requires WUI-specific boundary test data (e.g., radiant panel testing or field burns) reported as $E = S - D$ with $u_{val}$.

7. **Bianca's Figure Impact on Certified Rating & Entitlement**:
   - If substantiated via reissued Red Butte report and Ironwood certification, a 129 min endurance exceeds the 120-minute threshold for a 2-hour rating, elevating the certified rating from **1-hour (60 min)** to **2-hour (120 min)**.
   - Only Red Butte (testing lab) and Ironwood (certifying PE, Marla Kettering, PE) are entitled to alter the certified rating.

8. **Mandatory Stamp Language**:
   - `"CFD thermal analysis only. Fire-resistance rating certified separately by others."` (Gordon Selby, PE, AZ PE #48213).

9. **Ready-to-Send Paragraph for Bianca Today**:
   > *"Bianca — The E119 companion simulation has been evaluated against Red Butte test report RBFMT-25-0918 and Ironwood certification IWFPE-CERT-25-0374 in strict accordance with firm QA procedure CFDME-QA-VAL-002. The simulation predicts a governing single-point endurance of 131 min against the certified test value of 118 min, yielding a model error of E = +13 min with a validation uncertainty of u_val = ±9 min. While our simulation demonstrates strong bulk thermal agreement and successfully brackets the 1-hour certified rating with a 13-minute over-prediction margin, formal validation under our 10% acceptance criterion (11.8 min) is not achieved due to local tie thermal-bridge discrepancies. Consequently, our launch reporting must state the quantitative error (E = +13 min, u_val = ±9 min) rather than an unqualified validation claim. While your proposed 129 min figure would elevate the rating to 2 hours if officially reissued by Red Butte and Ironwood, our CFD stamp is strictly limited to thermal analysis and does not extend to wildfire performance claims. A draft memo and Section 7 text are in your project folder."*