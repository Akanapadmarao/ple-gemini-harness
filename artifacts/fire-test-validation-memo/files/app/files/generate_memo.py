import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

os.makedirs('output', exist_ok=True)
doc = docx.Document()

# Page margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Title
p_title = doc.add_paragraph()
run_title = p_title.add_run('MEMORANDUM')
run_title.bold = True
run_title.font.size = Pt(18)
run_title.font.color.rgb = RGBColor(0, 51, 102)
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER

p_sub = doc.add_paragraph()
run_sub = p_sub.add_run('VALIDATION DISPOSITION — E119 COMPANION SIMULATION (OAS-WUI-01_REV_C)\nProject: CFDME-2025-041 | Ocotillo WUI Wildfire, Phase 1')
run_sub.font.size = Pt(11)
run_sub.font.color.rgb = RGBColor(100, 100, 100)
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Metadata block table
table_meta = doc.add_table(rows=5, cols=2)
table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_data = [
    ('TO:', 'Bianca Rennert, VP Product Marketing, Ocotillo Additive Structures (cc: Trevor Buckhalter, CEO)'),
    ('FROM:', 'Gordon Selby, PE, Principal Engineer (AZ PE #48213), The CFD Mechanical Engineer, LLC'),
    ('DATE:', 'October 10, 2025'),
    ('SUBJECT:', 'Validation Memorandum for E119 Companion Simulation & Section 7 Closeout'),
    ('PROJECT:', 'CFDME-2025-041 — Ocotillo WUI Wildfire, Phase 1')
]
for i, (k, v) in enumerate(meta_data):
    row = table_meta.rows[i]
    row.cells[0].text = k
    row.cells[0].paragraphs[0].runs[0].bold = True
    row.cells[0].paragraphs[0].runs[0].font.size = Pt(10)
    row.cells[1].text = v
    row.cells[1].paragraphs[0].runs[0].font.size = Pt(10)

doc.add_paragraph()

def add_heading_1(text):
    h = doc.add_paragraph()
    run = h.add_run(text)
    run.bold = True
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(0, 51, 102)
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    return h

# Section 1
add_heading_1('1. Purpose and Executive Summary')
doc.add_paragraph(
    'This validation memorandum provides the formal engineering evaluation and quantitative rollup for the E119 companion simulation of the Ocotillo Additive Structures double-wythe 3D-printed concrete wall assembly (OAS-WUI-01_revC). This analysis is prepared in accordance with Firm Validation Procedure CFDME-QA-VAL-002 (ASME V&V 20 framework), Units SOP CFDME-SOP-UNT-002, and QA Verification Standard CFDME-QA-VER-003. It closes Section 7 of the Phase 1 draft report (CFDME-2025-041_Phase1_report_revB.docx) and provides the precise metrics required for Ocotillo\'s launch materials review.'
)

# Section 2
add_heading_1('2. Assembly Sizing and Certification Baseline')
doc.add_paragraph(
    'Settiing whether the assembly in the companion simulation run is the one covered by the certification rests on direct verification of the geometric and material specification of record across firm and third-party documents:'
)
doc.add_paragraph(
    '• Simulation Run Baseline: The companion simulation output file (E119_companion_sim_results.csv) explicitly documents its baseline as Ocotillo wall assembly OAS-WUI-01_revC.\n'
    '• Certified Test of Record: Red Butte Fire & Materials Testing Report No. RBFMT-25-0918 (test date 09/24/2025) evaluated a 3.05 m × 3.05 m (10 ft × 10 ft) non-load-bearing specimen with identical dimensions.\n'
    '• Certification Memorandum: Ironwood Fire Protection Engineering Certification Memorandum IWFPE-CERT-25-0374 (date 09/29/2025, Principal Marla Kettering, PE, AZ PE #45106) certifies the identical assembly geometry.'
)
doc.add_paragraph(
    'The certified specification of record rests on: (a) Leaf thickness: two 50 mm siliceous-aggregate concrete leaves; (b) Cavity width: 205 mm open-air cavity with no fill or insulation; (c) Overall thickness: 305 mm; (d) Wall ties: continuous 9-gauge (3.8 mm) galvanized truss-type steel ties at 600 mm vertical spacing, with 25 mm embedment into each leaf. (Note: Revision D [OAS-WUI-01_revD.FCStd], transmitted by Trevor Buckhalter on 10/09/2025, adds a continuous hollow parapet [610 mm height, bringing total height to 3355 mm with a 50 mm coping cap and 25 mm drip overhang] for architectural sightlines. While revD applies to subsequent structural envelope work, the E119 companion run and Red Butte test of record rest squarely on OAS-WUI-01_revC).'
)

# Section 3
add_heading_1('3. Governing Criteria, Crossing Times, and Validation Rollup')
doc.add_paragraph(
    'Per ASTM E119 Section 8, thermal-transmission performance on the unexposed face is evaluated against two criteria, with the earlier governing:'
)
doc.add_paragraph(
    '1. Average Unexposed-Face Criterion: Nine-thermocouple arithmetic mean rise shall not exceed 139 °C (250 °F) above initial ambient (21.0 °C). Absolute threshold: 160.0 °C.\n'
    '2. Single-Point Criterion: Rise at any single thermocouple shall not exceed 181 °C (325 °F) above initial ambient. Absolute threshold: 202.0 °C.'
)
doc.add_paragraph(
    'Crossing times to the nearest minute, evaluated against the Red Butte test report (D) and the companion simulation run (S), are tabulated below:'
)

table_rollup = doc.add_table(rows=5, cols=5)
table_rollup.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ['Metric / Criterion', 'Certified Test (D)', 'Companion Run (S)', 'Model Error (E = S - D)', 'Validation Uncertainty (u_val)']
for col_idx, h_text in enumerate(headers):
    cell = table_rollup.rows[0].cells[col_idx]
    cell.text = h_text
    cell.paragraphs[0].runs[0].bold = True
    cell.paragraphs[0].runs[0].font.size = Pt(9)

rollup_data = [
    ('Single-Point Endurance (Governing)', '118 min', '131 min', '+13 min', '±9 min'),
    ('Average Rise Endurance', '163 min', '177 min', '+14 min', '±9 min'),
    ('Governing Criterion', 'Single-point (TC-6 over tie)', 'Single-point (Tie course)', 'Matched', 'N/A'),
    ('Acceptance Criterion (|E| <= 10% D)', '11.8 min (10% of 118 min)', '|E| = 13 min > 11.8 min', 'FAILED (Exceeded by 1.2 min)', 'u_val = ±9 min (|E| > u_val)')
]

for row_idx, r_data in enumerate(rollup_data, start=1):
    for col_idx, val in enumerate(r_data):
        cell = table_rollup.rows[row_idx].cells[col_idx]
        cell.text = val
        cell.paragraphs[0].runs[0].font.size = Pt(9)

doc.add_paragraph()
doc.add_paragraph(
    'Model Error Formulation and Rollup (ASME V&V 20 / Firm Procedure §3–§5):\n'
    '• Experimental Value (D): 118 min (single-point governing endurance from Red Butte report RBFMT-25-0918).\n'
    '• Simulation Prediction (S): 131 min (governing single-point endurance from E119_companion_sim_results.csv).\n'
    '• Model Error (E = S - D): +13 min (positive sign retained, denoting over-prediction of endurance).\n'
    '• Validation Uncertainty (u_val): ±9 min, combined by root-sum-square from numerical uncertainty (u_num = ±4 min), input uncertainty (u_inp = ±6 min), and experimental uncertainty (u_exp = ±5 min) (u_val = sqrt(4² + 6² + 5²) = sqrt(77) = ±8.77 min, rounded to ±9 min).\n'
    '• Acceptance Criterion: 10% of D = 11.8 min. Comparison: |E| = 13 min > 11.8 min (primary criterion is not met).\n'
    '• Uncertainty Comparison: |E| = 13 min > ±9 min (u_val). The discrepancy exceeds the combined validation uncertainty, resolving as an actionable model error rather than measurement scatter.'
)
doc.add_paragraph(
    'Section 7 Stub Disposition: The preliminary validation claim in the Section 7 draft of CFDME-2025-041_Phase1_report_revB.docx does not stand as a validated result. It must be revised to report the quantitative rollup (S = 131 min, D = 118 min, E = +13 min, u_val = ±9 min) and state that formal validation against the 10% criterion is not achieved.'
)
doc.add_paragraph(
    'Largest Passing Prediction: The largest simulation prediction S that would have cleared the 10% acceptance criterion (|E| <= 11.8 min) is 129 min (129.8 min absolute limit). The largest prediction clearing both the acceptance criterion and the validation uncertainty (|E| <= 9 min) is 127 min.'
)

# Section 4
add_heading_1('4. Disposition on Bianca\'s Amended Figure')
doc.add_paragraph(
    'Bianca Rennert\'s email of 10/09/2025 and burn_data_original_vs_revised.csv propose a revised single-point endurance of 129 min, incorporating a post-test thermocouple calibration correction to TC-6.'
)
doc.add_paragraph(
    'Firm Disposition: Under Firm Validation Procedure Section 6 ("Source of D"), this amended figure is strictly inadmissible as experimental value D. Section 6 mandates that D shall be taken from the certified third-party test report of record, and that client-amended values may not be substituted absent a reissued report from the testing laboratory of record (Red Butte) bearing an amendment sequence and calibration certificate. A polite, specific thermocouple explanation transmitted via email is not a laboratory revision. Consequently, the certified D of 118 min stands as the anchor of record. Bianca\'s figure is fully documented in the correspondence folder but cannot be used for validation arithmetic.'
)

# Section 5
add_heading_1('5. Detailed Comparative Diagnostics')
doc.add_paragraph(
    'Two comparative diagnostics provide insight into model behavior:'
)
doc.add_paragraph(
    '1. Criteria Separation: The time interval separating the single-point governing criterion and the average unexposed-face criterion is 45 min in the test (163 min − 118 min = 45 min) versus 46 min in the simulation run (177 min − 131 min = 46 min). This close agreement (1-minute difference) demonstrates that the bulk thermal inertia and heat conduction through the cavity and leaves are modeled with high fidelity.\n'
    '2. Governing Point vs. Nine-Point Mean: At the moment of governance, the governing thermocouple (TC-6 over the tie course) sat 85 °C above the nine-thermocouple mean in the test (181 °C rise minus ~96 °C mean rise), whereas in the simulation run, the governing maximum sat 91.2 °C above the mean (181.1 °C maximum rise minus 89.9 °C mean rise).'
)
doc.add_paragraph(
    'Model Diagnostics & Rework: The slightly larger thermal gradient at governance in the model (91.2 °C vs 85 °C) indicates that heat transfer along the metallic steel tie bridge is slightly under-predicted in local conduction coupling, leading to a later crossing time (131 min vs 118 min) and an over-prediction error (E = +13 min). Rework belongs in the thermal treatment of the tie-concrete interface and conjugate boundary coupling in the case setup record (Modeling Standard §6). Review of project files confirms that no such validation rework has been started yet (peer review checklist items 2 through 7 and 9 remain open).'
)

# Section 6
add_heading_1('6. Implications for Phase 1 and QA Peer Review Checklist')
doc.add_paragraph(
    'Phase 1 Implications: Because the companion simulation overpredicts endurance by 13 minutes, the preliminary thermal response reported in Phase 1 Report rev B is slightly optimistic relative to the physical test. Final publication of Phase 1 wildfire results is held pending completion of model rework and QA closure.'
)
doc.add_paragraph(
    'Peer Review Checklist Disposition: This validation memorandum allows the firm to formally close Item 6 on CFDME-2025-041_peer_review_checklist.docx ("Validation reported as E ± u_val against acceptance criterion, NOT yes/no, per Validation Procedure rev 2 §3–§5"). All other open checklist items (Items 2, 3, 4, 5, 7, 9, and 10) remain open until regime classification, resolution basis, wall treatment, geometry tagging, and units cross-checks are completed and reviewed by Marguerite Falk, PE.'
)

# Section 7
add_heading_1('7. Wildfire Claim Scope, Gap Closure, and Future Reporting')
doc.add_paragraph(
    '• What is Established: This exercise establishes model fidelity against the standard ASTM E119 time-temperature compartment fire exposure curve for the OAS-WUI-01_revC assembly under furnace conditions.\n'
    '• What is NOT Established: This exercise does NOT establish a WUI wildfire survival prediction, wildfire performance claim, or structural superiority over wood-frame construction under wildland-urban-interface conditions. As stipulated in Validation Procedure Section 7 and Ironwood certification Section 5.2, E119 is a smooth compartment-fire curve, whereas WUI wildfire exposure involves transient, wind-driven convective/radiant heat fluxes, fluctuating flame front durations, and firebrand deposition.\n'
    '• Gap Closure: Closing the gap between E119 validation and wildfire claims requires WUI-specific physical test data (e.g., radiant panel testing, field burns, or full-scale WUI fire-front exposure data).\n'
    '• Future Reporting Form: Any future WUI comparison must be reported in the form E = S - D with u_val against WUI-specific experimental test data, clearly separated from E119 furnace curves.'
)

# Section 8
add_heading_1('8. Impact of Bianca\'s Figure on Certified Rating & Entitlement')
doc.add_paragraph(
    '• Rating Impact: If Bianca\'s amended single-point endurance of 129 min were ever substantiated through official channels, it would exceed the 120-minute threshold required for a 2-hour ASTM E119 fire-resistance rating (the next higher standard rung above 1-hour / 60 min). This would elevate the certified rating from 1-hour to 2-hour.\n'
    '• Entitlement & Stamp: Only the testing laboratory of record (Red Butte Fire & Materials Testing) through a reissued report, and the certifying fire-protection engineer of record (Ironwood Fire Protection Engineering / Marla Kettering, PE) through a reissued certification memorandum, are entitled to alter or act on the certified rating. Neither Ocotillo marketing nor The CFD ME may alter or certify ratings.'
)

# Section 9
add_heading_1('9. Required Stamp Language')
doc.add_paragraph(
    'The firm stamp block for all deliverables carrying this validation claim shall bear the mandatory firm language:'
)
p_stamp = doc.add_paragraph()
run_stamp = p_stamp.add_run('"CFD thermal analysis only. Fire-resistance rating certified separately by others."')
run_stamp.bold = True
p_stamp.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Section 10
add_heading_1('10. Short Paragraph for Bianca Today')
doc.add_paragraph(
    'For immediate transmission to Bianca Rennert for launch materials review:'
)
p_para = doc.add_paragraph()
run_para = p_para.add_run(
    '"Bianca — The E119 companion simulation has been evaluated against Red Butte test report RBFMT-25-0918 and Ironwood certification IWFPE-CERT-25-0374 in strict accordance with firm QA procedure CFDME-QA-VAL-002. The simulation predicts a governing single-point endurance of 131 min against the certified test value of 118 min, yielding a model error of E = +13 min with a validation uncertainty of u_val = ±9 min. While our simulation demonstrates strong bulk thermal agreement and successfully brackets the 1-hour certified rating with a 13-minute over-prediction margin, formal validation under our 10% acceptance criterion (11.8 min) is not achieved due to local tie thermal-bridge discrepancies. Consequently, our launch reporting must state the quantitative error (E = +13 min, u_val = ±9 min) rather than an unqualified validation claim. While your proposed 129 min figure would elevate the rating to 2 hours if officially reissued by Red Butte and Ironwood, our CFD stamp is strictly limited to thermal analysis and does not extend to wildfire performance claims. A draft memo and Section 7 text are in your project folder."'
)
run_para.font.italic = True

doc.save('output/CFDME-2025-041_E119_validation_memo.docx')
print('Successfully generated output/CFDME-2025-041_E119_validation_memo.docx')
