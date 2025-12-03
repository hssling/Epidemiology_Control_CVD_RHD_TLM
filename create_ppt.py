from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# Create presentation
prs = Presentation()

# Slide layout definitions
title_slide_layout = prs.slide_layouts[0]
content_slide_layout = prs.slide_layouts[1]
two_content_layout = prs.slide_layouts[3]

def add_title_slide(title, subtitle=""):
    slide = prs.slides.add_slide(title_slide_layout)
    slide.shapes.title.text = title
    if subtitle:
        slide.placeholders[1].text = subtitle
    return slide

def add_content_slide(title, content):
    slide = prs.slides.add_slide(content_slide_layout)
    slide.shapes.title.text = title
    if content:
        slide.placeholders[1].text = content
    return slide

def add_two_content_slide(title, left_title, left_content, right_title, right_content):
    slide = prs.slides.add_slide(two_content_layout)
    slide.shapes.title.text = title
    slide.placeholders[1].text = left_title + "\n\n" + left_content
    slide.placeholders[2].text = right_title + "\n\n" + right_content
    return slide

def add_placeholder_visual(slide, description):
    # Add a placeholder rectangle with text
    left = Inches(4)
    top = Inches(2)
    width = Inches(4)
    height = Inches(3)
    shape = slide.shapes.add_shape(1, left, top, width, height)  # Rectangle shape
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(200, 200, 200)
    shape.text = f"Visual: {description}"
    return shape

# Title Slide
add_title_slide(
    "Epidemiology of CVD and RHD",
    "Teaching Learning Material for MBBS Students\nContext: India and Global Perspective"
)

# Introduction
add_content_slide(
    "Introduction",
    "This TLM covers CVD and RHD with focus on epidemiology.\nTopics: Definition, epidemiology, risk factors, natural history, classifications, clinical features, complications, management, prevention, and control.\nSources: WHO 2025, CDC, AHA, ICMR data for India."
)

# References
add_content_slide(
    "References and Sources",
    "• WHO reports on CVD and RHD\n• CDC statistics\n• AHA guidelines\n• Journals: Circulation, Lancet, NEJM\n• ICMR Indian context"
)

# CVD - Definition
slide = add_content_slide("Cardiovascular Diseases (CVD)", "Definition")
slide.placeholders[1].text += "\n\nGroup of heart and blood vessel disorders: CHD, cerebrovascular disease, PAD, RHD, congenital heart disease, heart failure."
add_placeholder_visual(slide, "Heart anatomy diagram")

# CVD - Epidemiology
add_content_slide(
    "CVD Epidemiology",
    "Global (WHO 2025):\n• 19.8 million deaths (2022), 32% of all deaths\n• 38% of 18 million premature deaths (<70 yrs)\n• 85% due to heart attack/stroke\n• >3 quarters in LMICs\n\nIndia (ICMR 2022):\n• 2.8 million deaths annually\n• ~10 million new cases/year\n• Leading cause: 25% of mortality\n• High burden: Punjab, Kerala, Andhra Pradesh\n\nTrends:\n• Declining in HICs (prevention)\n• Rising in India (urbanization, diabetes)\n\nAge/Gender: Males > females, >40 yrs\nRegional: South Asia (e.g., India 25-30% global CVD)"
)
slide = prs.slides[-1]
add_placeholder_visual(slide, "Global CVD death rates chart\nIndia vs World mortality pyramid")

# CVD - Risk Factors
add_two_content_slide(
    "CVD Risk Factors",
    "Modifiable",
    "• Hypertension: Increases risk 2-3x; control <140/90 mmHg\n• Smoking: Doubles risk; contributes 10% CVD deaths\n• Dyslipidemia: High LDL, low HDL; statins reduce risk\n• Diabetes Mellitus: Triples risk; 50% diabetics die from CVD\n• Obesity/Inactivity: BMI>30 doubles risk; <150 min/week exercise recommended\n• Unhealthy Diet: High salt, fats; >5 fruits/veggies daily, <2g salt\n• Harmful Alcohol: Moderate protective; excess increases AFib, HTN",
    "Non-Modifiable",
    "• Age: Risk doubles every 10 yrs after 40\n• Gender: Males higher; females ↑ post-menopause\n• Family History: Genetic (e.g., FH; LDL >190)\n• Ethnicity: Higher in South Asians (e.g., Indians vs Europeans)\n\nAir Pollution: Indoor/outdoor associated with higher risk"
)

# CVD - Natural History
add_content_slide(
    "CVD Natural History",
    "• Initiation: Endothelial damage → Plaque formation.\n• Progression: Stenosis, rupture → Thrombosis.\n• Manifestation: Angina, MI, stroke, HF.\n• End stage: Disability, death.\n\nTime course: Starts in childhood, clinical in middle age."
)
slide = prs.slides[-1]
add_placeholder_visual(slide, "Atherosclerosis progression diagram")

# CVD - Classifications
add_content_slide(
    "CVD Classifications",
    "• CAD: Atherosclerotic coronary narrowing\n• Cerebrovascular: Stroke (ischemic/hemorrhagic)\n• PAD: Peripheral atherosclerosis\n• Cardiomyopathies\n• Valvular: Rheumatic/degenerative\n• Arrhythmias\n• Congenital\n• Hypertensive heart disease"
)

# CVD - Clinical Features
add_content_slide(
    "CVD Clinical Features",
    "• Symptoms: Chest pain, dyspnea, weakness, syncope, edema.\n• Signs: HTN, murmurs, JVP↑, cyanosis.\n• Diagnosis: ECG, Echo, Angiography, Troponin."
)
slide = prs.slides[-1]
add_placeholder_visual(slide, "ECG rhythm strip example")

# CVD - Complications
add_content_slide(
    "CVD Complications",
    "• Heart Failure (leading, 50% 5-year survival)\n• MI (~1.8M deaths)\n• Stroke (~6M deaths)\n• Arrhythmias (SCD)\n• Renal failure\n• Elderly: Dementia, depression"
)

# CVD - Management
add_content_slide(
    "CVD Management",
    "Acute MI: Thrombolysis, reperfusion, aspirin.\nChronic: ACEI, BB, statins, diuretics.\nInterventional: Angioplasty, CABG.\nLifestyle: Diet, exercise, quit smoking."
)

# CVD - Prevention
add_content_slide(
    "CVD Prevention and Control",
    "Primary: Address risk factors; WHO HEARTS.\nSecondary: Post-event antiplatelets, BP/statins.\nPopulation: Tobacco tax, healthy policies; NPCDCS (India).\nScreening: BP, diabetes checks."
)
slide = prs.slides[-1]
add_placeholder_visual(slide, "WHO HEARTS infographic")

# RHD - Definition
add_content_slide(
    "Rheumatic Heart Disease (RHD)", "Definition"
)
slide.placeholders[1].text += "\n\nChronic condition from untreated strep pharyngitis → RF → Valvular damage (mitral, aortic). Preventable, major CVD in LMICs."

# RHD - Epidemiology
add_content_slide(
    "RHD Epidemiology",
    "• 55 million affected, 360,000 deaths annually (WHO 2025).\n• Most acquired heart disease <25 years.\n• India: ~10-20 lakh cases.\n• High in children/adolescents LMICs; socioeconomic factors.\n\n[India: High in rural, poor states]"
)
slide = prs.slides[-1]
add_placeholder_visual(slide, "India RHD prevalence map")

# RHD - Risk Factors
add_content_slide(
    "RHD Risk Factors",
    "• Untreated strep throat → RF\n• Poverty, overcrowding, poor hygiene\n• Recurrent RF → Progressive damage\n• Genetic susceptibility"
)

# RHD - Natural History
add_content_slide(
    "RHD Natural History",
    "Acute RF: Arthritis, fever.\nLatent: Asymptomatic damage.\nChronic: Regurgitation/stenosis → HF.\nEnd stage: Progressive HF, AFib; poor prognosis if untreated."
)
slide = prs.slides[-1]
add_placeholder_visual(slide, "Heart valve damage progression")

# RHD - Classifications
add_content_slide(
    "RHD Classifications",
    "Severity: Mild/asymptomatic → Moderate → Severe.\nValves: Mitral (90%), Aortic.\nStages: No involvement → Regurgitation → Stenosis.\nDiagnosis: Modified Jones (RF); Echo (≥moderate regurgitation)."
)

# RHD - Clinical Features
add_two_content_slide(
    "RHD Clinical Features",
    "Acute RF",
    "Fever, migratory arthritis, erythema marginatum, nodules, chorea",
    "Chronic RHD",
    "Dyspnea, orthopnea, chest pain, palpitations, hemoptysis\nSigns: Mitral facies, murmurs"
)

# RHD - Complications
add_content_slide(
    "RHD Complications",
    "• Heart Failure (NYHA II-IV)\n• AFib (stroke risk↑)\n• Infective endocarditis\n• Embolism (stroke)\n• Pulmonary HTN\n• Young death (20-40 yrs)"
)

# RHD - Management
add_content_slide(
    "RHD Management",
    "Acute RF: Penicillin, NSAIDs, corticosteroids.\nChronic: Diuretics, BB, anticoagulants.\nSurgical: Valvuloplasty, replacement.\nMonitoring: Regular echo."
)

# RHD - Prevention
add_content_slide(
    "RHD Prevention and Control",
    "Primary: Treat all strep throats.\nSecondary: Long-term penicillin (5 yrs to lifelong).\nPublic health: Living standards, vaccine; WHO RHF."
)

# Case Studies
add_two_content_slide(
    "Case Studies",
    "Case 1: Young Male with Chest Pain",
    "45-yr smoker, angina; CAD diagnosis; statins, lifestyle.",
    "Case 2: Child with Joint Pain",
    "10-yr post-pharyngitis; Acute RF; penicillin prophylaxis."
)

# Self-Assessment
add_content_slide(
    "Self-Assessment",
    "1. Major CVD modifiable risk factors?\n2. RHD natural history.\n3. Secondary prevention differences.\n4. RHD complications.\n5. WHO CVD strategies."
)

# Conclusion
add_content_slide(
    "Conclusion",
    "CVD/RHD epidemiology key for MBBS; focus primary prevention: Lifestyle, treat RF.\nHigh burden India: Integrate into health systems.\nUpdates: WHO, national programs."
)

# Save the presentation
prs.save('TLM_CVD_RHD_India_PPT.pptx')
print("PPT created successfully: TLM_CVD_RHD_India_PPT.pptx")
