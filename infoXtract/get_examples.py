import langextract as lx
import textwrap

def get_examples():
    examples = [
        lx.data.ExampleData(
            text=textwrap.dedent("""\
        Published in the Caspian Journal of Internal Medicine (Field/Specialty: Internal Medicine) in 2024, this prospective, observational study from Kazakhstan examined dabigatran pharmacokinetics in 150 patients with non-valvular atrial fibrillation treated with dabigatran 150 mg twice daily. The work was conducted by investigators affiliated with the Department of Arrhythmology, National Research Cardiac Surgery Center, Turan 38, Astana, Kazakhstan; Hospital of the Medical Center of the Office of the President, E 495, Astana, Kazakhstan. The study focused on genetic determinants of exposure, specifically ABCB1 (rs4148738, rs1045642, rs2032582, rs1128503) and CES1 (rs8192935, rs71647871, rs2244613) polymorphisms.
        Methods. Blood sampling targeted pharmacokinetic time points, with peak levels obtained 1–3 h post-dose and trough levels at 10–11 h. Laboratory testing employed an AST-TOP 500 analyzer (Instrumentation Laboratory, San Diego, CA, USA) with original reagent sets from the same company. Routine coagulation assays included PT, APTT, and TT. Pre-analytical handling specified citrated plasma and centrifugation at 3,000 rpm for 10 min (storage temperature not reported). Assay modality for direct dabigatran quantification (HPLC-MS, ECT/dTT/TT, or calibrated anti-Xa for factor-Xa inhibitors) was not reported; no measurements were stratified by other DOACs (apixaban, rivaroxaban, edoxaban, betrixaban).
        Results/Reporting. Numerical peak/trough dabigatran concentrations, assay-specific thresholds/cutoffs (e.g., 30/50/75/100 ng/mL), and turnaround time were not reported. Clinical outcomes (bleeding, thromboembolism, stroke/TIA, PE, DVT), associations between DOAC levels and outcomes, and diagnostic performance of comparator assays (PT, APTT, dilute thrombin time, TT, LMWH-calibrated anti-Xa, viscoelastic testing, thrombin generation) were not reported. Indications for obtaining DOAC levels (e.g., adherence assessment, exposure evaluation, bariatric surgery, drug–drug interactions, CKD, obesity, peri-procedural testing, dose-adjustment guidance, method comparisons, or risk-outcome modeling) were likewise not reported.
        """),
            extractions=[
                # Simple single-field exact matches
                lx.data.Extraction(
                    extraction_class="Journal",
                    extraction_text="Caspian Journal of Internal Medicine",
                    attributes={}
                ),
                lx.data.Extraction(
                    extraction_class="Journal Field/Specialty",
                    extraction_text="Internal Medicine",
                    attributes={}
                ),
                lx.data.Extraction(
                    extraction_class="Publication Year",
                    extraction_text="2024",
                    attributes={}
                ),
                lx.data.Extraction(
                    extraction_class="Country of First Author",
                    extraction_text="Kazakhstan",
                    attributes={}
                ),
                lx.data.Extraction(
                    extraction_class="Affiliation of First Author",
                    extraction_text="Department of Arrhythmology, National Research Cardiac Surgery Center, Turan 38, Astana, Kazakhstan; Hospital of the Medical Center of the Office of the President, E 495, Astana, Kazakhstan",
                    attributes={}
                ),

                # Study design (anchor text must be in the summary)
                lx.data.Extraction(
                    extraction_class="Study design",
                    extraction_text="prospective, observational study",
                    attributes={
                        "Prospective/Retrospective/Cross-sectional": "prospective",
                        "Case Report": "No value found",
                        "Case Series": "No value found",
                        "Cohort (Interventional)": "No value found",
                        "Cohort (Observational)": "observational",
                        "Randomized Controlled Trial": "No value found",
                        "Pharmacokinetic Analysis": "pharmacokinetics",
                    }
                ),

                # Patient population
                lx.data.Extraction(
                    extraction_class="Patient population",
                    extraction_text="150 patients",
                    attributes={
                        "Total number of patients included in each study": "150",
                    }
                ),

                # Patient population 1 (anchor: exact span from text)
                lx.data.Extraction(
                    extraction_class="Patient population 1",
                    extraction_text="dabigatran 150 mg twice daily",
                    attributes={
                        "DOACs included": "dabigatran",
                        "Apixaban": "No value found",
                        "Rivaroxaban": "No value found",
                        "Edoxaban": "No value found",
                        "Betrixaban": "No value found",
                        "Dabigatran": "150 mg twice daily",
                    }
                ),

                # Patient population 2 (indication anchor)
                lx.data.Extraction(
                    extraction_class="Patient population 2",
                    extraction_text="non-valvular atrial fibrillation",
                    attributes={
                        "Indication for anticoagulation": "non-valvular AF",
                        "AF": "non-valvular AF",
                        "Treatment of VTE": "No value found",
                        "Prevention of VTE": "No value found",
                        "Other": "No value found",
                        "Not Reported": "No value found",
                    }
                ),

                # Patient population 3 (genetic focus anchor: exact long span)
                lx.data.Extraction(
                    extraction_class="Patient population 3",
                    extraction_text="ABCB1 (rs4148738, rs1045642, rs2032582, rs1128503) and CES1 (rs8192935, rs71647871, rs2244613) polymorphisms",
                    attributes={
                        "Relevant patient subgroups studied or focus": "ABCB1 and CES1 polymorphisms",
                        "High body weight (obesity)": "No value found",
                        "Low body weight": "No value found",
                        "Chronic kidney disease/dialysis": "No value found",
                        "Bariatric surgery/malabsorption": "No value found",
                        "Drug-DOAC pharmacokinetic interactions": "No value found",
                        "Advanced age/frailty": "No value found",
                        "Elective procedure/surgery": "No value found",
                        "Urgent/emergent procedure/surgery": "No value found",
                        "Acute stroke/thrombolysis": "No value found",
                        "DOAC-associated bleeding + DOAC Reversal": "No value found",
                        "Genetic polymorphism (e.g., CYP polymorphism)": "ABCB1 (rs4148738, rs1045642, rs2032582, rs1128503) and CES1 (rs8192935, rs71647871, rs2244613)",
                    }
                ),

                # Indications for DOAC Level Measurement (anchor phrase exists)
                lx.data.Extraction(
                    extraction_class="Indications for DOAC Level Measurement",
                    extraction_text="Indications for obtaining DOAC levels",
                    attributes={
                        "Confirm adherence": "No value found",
                        "Evaluate DOAC level exposure": "No value found",
                        "Bariatric surgery": "No value found",
                        "Drug-DOAC interaction": "No value found",
                        "Chronic kidney failure": "No value found",
                        "Obesity": "No value found",
                        "Residual DOAC level after elective interruption": "No value found",
                        "Identify predictors of DOAC level exposure": "No value found",
                        "Cmax, Ctrough, AUC": "No value found",
                        "Guide clinical decision-making": "No value found",
                        "Urgent surgery": "No value found",
                        "Major bleeding and reversal agent administration": "No value found",
                        "Thrombolysis": "No value found",
                        "Guide dose adjustment (i.e., DOAC dose increase or decrease)": "No value found",
                        "Measure correlation with other laboratory techniques": "No value found",
                        "Conventional coagulation testing (e.g., prothrombin time)": "No value found",
                        "HPLC-MS vs calibrated anti-Xa measurement": "No value found",
                        "Risk prediction and clinical outcome association": "No value found",
                        "Bleeding": "No value found",
                        "Thrombosis": "No value found",
                    }
                ),

                # DOAC Level Measurement (method anchor)
                lx.data.Extraction(
                    extraction_class="DOAC Level Measurement",
                    extraction_text="AST-TOP 500 analyzer (Instrumentation Laboratory, San Diego, CA, USA)",
                    attributes={
                        "Stratified by apixaban, rivaroxaban, edoxaban, betrixaban vs dabigatran": "No value found",
                        "Methodology": "AST-TOP 500 analyzer (Instrumentation Laboratory, San Diego, CA, USA)",
                        "HPLC-MS (ng/mL)": "No value found",
                        "Calibrated anti-Xa level (ng/mL or IU/mL)": "No value found",
                        "Ecarin chromogenic assay/ecarin clotting time (ECT)/thrombin time (TT)/dilute thrombin time (dTT)": "No value found",
                    }
                ),

                # DOAC Level Measurement 1 (reagents anchor)
                lx.data.Extraction(
                    extraction_class="DOAC Level Measurement 1",
                    extraction_text="original reagent sets from the same company",
                    attributes={
                        "Reagent Selection (for DOAC level measurement)": "original sets of reagents from the same company",
                    }
                ),

                # DOAC Level Measurement 2 (pre-analytical anchor)
                lx.data.Extraction(
                    extraction_class="DOAC Level Measurement 2",
                    extraction_text="citrated plasma and centrifugation at 3,000 rpm for 10 min",
                    attributes={
                        "Pre-analytical variables and assay conditions": "No value found",
                        "Blood collection procedures (needle gauge, tourniquet technique)": "No value found",
                        "Collection tubes type (e.g., 2.7% citrate Becton Dickinson)": "citrated plasma",
                        "Centrifugation speed": "3,000 rpm for 10 min",
                        "Storage temperature (e.g., -80C)": "No value found",
                    }
                ),

                # Coagulation Testing (anchor: exact assay list)
                lx.data.Extraction(
                    extraction_class="Coagulation Testing",
                    extraction_text="PT, APTT, and TT",
                    attributes={
                        "Overall, and stratified by each DOAC": "No value found",
                        "Prothrombin time (PT)": "PT",
                        "Activated partial thromboplastin time (aPTT)": "APTT",
                        "Thrombin time (TT)": "TT",
                    }
                ),

                # Timing (anchor: exact phrase that includes both peak and trough)
                lx.data.Extraction(
                    extraction_class="Timing of DOAC level measurement relative to DOAC intake",
                    extraction_text="peak levels obtained 1–3 h post-dose and trough levels at 10–11 h",
                    attributes={
                        "Peak level (2-4 hours post-dose)": "1–3 h after the administration of dabigatran",
                        "Trough level (just prior to next dose)": "10–11 h",
                        "~ 11 hours post-dose for apixaban and dabigatran": "10–11 h",
                        "~23 hours post-dose for rivaroxaban and edoxaban": "No value found",
                        "Random level": "No value found",
                        "Timing not reported": "No value found",
                    }
                ),

                # Peak DOAC Level Result (use timing phrase as anchor)
                lx.data.Extraction(
                    extraction_class="Peak DOAC Level Result (measured 2-4 hours post-dose)",
                    extraction_text="peak levels obtained 1–3 h post-dose",
                    attributes={
                        "Apixaban — 10 mg po BID": "No value found",
                        "Apixaban — 5 mg po BID": "No value found",
                        "Apixaban — 2.5 mg po BID": "No value found",
                        "Rivaroxaban — 15 mg po BID": "No value found",
                        "Rivaroxaban — 20 mg po OD": "No value found",
                        "Rivaroxaban — 15 mg po OD": "No value found",
                        "Rivaroxaban — 10 mg po OD": "No value found",
                        "Edoxaban — 60 mg po OD": "No value found",
                        "Edoxaban — 30 mg po OD": "No value found",
                        "Dabigatran — 150 mg po BID": "No value found",
                        "Dabigatran — 110 mg po BID": "No value found",
                    }
                ),

                # Trough DOAC Level Result (use timing phrase as anchor)
                lx.data.Extraction(
                    extraction_class="Trough DOAC Level Result (measured 2-4 hours post-dose)",
                    extraction_text="trough levels at 10–11 h",
                    attributes={
                        "Apixaban — 10 mg po BID": "No value found",
                        "Apixaban — 5 mg po BID": "No value found",
                        "Apixaban — 2.5 mg po BID": "No value found",
                        "Rivaroxaban — 15 mg po BID": "No value found",
                        "Rivaroxaban — 20 mg po OD": "No value found",
                        "Rivaroxaban — 15 mg po OD": "No value found",
                        "Rivaroxaban — 10 mg po OD": "No value found",
                        "Edoxaban — 60 mg po OD": "No value found",
                        "Edoxaban — 30 mg po OD": "No value found",
                        "Dabigatran — 150 mg po BID": "No value found",
                        "Dabigatran — 110 mg po BID": "No value found",
                    }
                ),

                # Thresholds/cutoffs (anchor: exact phrase)
                lx.data.Extraction(
                    extraction_class="Reported DOAC concentration thresholds/cutoffs",
                    extraction_text="assay-specific thresholds/cutoffs (e.g., 30/50/75/100 ng/mL)",
                    attributes={
                        "30 ng/mL": "No value found",
                        "50 ng/mL": "No value found",
                        "75 ng/mL": "No value found",
                        "100 ng/mL": "No value found",
                        "Other": "No value found",
                    }
                ),

                # Turnaround time (anchor: phrase appears in same sentence)
                lx.data.Extraction(
                    extraction_class="Reported turnaround time",
                    extraction_text="turnaround time",
                    attributes={
                        "Reported turnaround time": "No value found",
                    }
                ),

                # Outcomes (anchor: exact phrase)
                lx.data.Extraction(
                    extraction_class="Reported Clinical Outcome Estimates",
                    extraction_text="Clinical outcomes (bleeding, thromboembolism, stroke/TIA, PE, DVT)",
                    attributes={
                        "Bleeding/Hemostasis": "No value found",
                        "Thromboembolism": "No value found",
                        "Stroke/Transient Ischemic Attack (TIA)": "No value found",
                        "Pulmonary embolism (PE)": "No value found",
                        "Deep venous thrombosis (DVT)": "No value found",
                    }
                ),

                # Associations (anchor: exact phrase exists)
                lx.data.Extraction(
                    extraction_class="Associations Between DOAC Levels and Clinical Outcomes",
                    extraction_text="associations between DOAC levels and outcomes",
                    attributes={
                        "Bleeding/Hemostasis": "No value found",
                        "Thromboembolism": "No value found",
                        "Stroke/Transient Ischemic Attack (TIA)": "No value found",
                        "Pulmonary embolism (PE)": "No value found",
                        "Deep venous thrombosis (DVT)": "No value found",
                    }
                ),

                # Diagnostic performance (anchor: exact phrase)
                lx.data.Extraction(
                    extraction_class="Diagnostic Performance of Comparator Assays",
                    extraction_text="diagnostic performance of comparator assays",
                    attributes={
                        "Coagulation testing": "No value found",
                        "Prothrombin time": "No value found",
                        "Activated partial thromboplastin time": "No value found",
                        "Dilute thrombin time": "No value found",
                        "Thrombin Time": "No value found",
                        "Anti-Xa assays with LMWH calibrators (IU/mL)": "No value found",
                        "Viscoelastic testing": "No value found",
                        "Thrombin generation assays": "No value found",
                    }
                ),
            ]
        )
    ]
    return examples