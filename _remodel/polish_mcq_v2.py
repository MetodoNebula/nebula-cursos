# Pulido comercial — ampliación de 40 explicaciones MCQ cortas (<40 chars)
import os, json, shutil
from datetime import datetime
ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

EXPL = {
    # --- Chemistry (3) ---
    "MCQ-C02-02-1": "The mass number counts protons plus neutrons, so the number of neutrons is $A-Z=19-9=10$. Option B (9) confuses neutrons with the proton number, and C (19) just reads the mass number without subtracting.",
    "MCQ-C03-02-1": "Add the atomic masses weighted by the subscripts: $M_r = 40+12+3\\times16 = 40+12+48 = 100$. Option A (68) forgets one oxygen ($40+12+2\\times16$), and D (140) wrongly multiplies the carbon by three as well.",
    "MCQ-C03-03-1": "Convert mass to moles with $n=m/M = 36\\div18 = 2.0\\,\\mathrm{mol}$. Option B (0.5) flips the fraction to $18/36$, and A (36) treats the mass number as if it were already the amount in moles.",

    # --- Physics U01 (2) ---
    "MCQ-MOTION-01-1": "The object's length is the difference between the end and start marks: $9.4-2.0=7.4\\,\\mathrm{cm}$. Option B (9.4) reads only the final mark, forgetting the ruler did not start at zero; A and C come from the common slip of subtracting the wrong way or adding.",
    "MCQ-MOTION-01-2": "The period is the time for one complete oscillation, so divide the total time by the number of oscillations: $T=34.0\\div20=1.70\\,\\mathrm{s}$. Option A inverts the fraction (giving a frequency-like value), and B multiplies instead of dividing.",

    # --- Physics U02 (3) ---
    "MCQ-P02-01-1": "Weight is $W=mg$, so $W=2.0\\times9.8=19.6\\,\\mathrm{N}$. Option A (20 N) rounds $g$ to 10 N/kg, which is only valid when the question tells you to; B adds instead of multiplying, and C quotes the mass as if it were already the weight.",
    "MCQ-P02-01-2": "Mass is $m=W/g$, so $m=686\\div9.8=70\\,\\mathrm{kg}$. Option A multiplies by $g$ instead of dividing, and C quotes the weight as a mass by ignoring the units.",
    "MCQ-P02-01-3": "Weight on Earth is $W=mg=12\\times9.8=117.6\\,\\mathrm{N}$. Mass is the same everywhere, so only the local $g$ changes; option C just repeats the Moon weight, and A uses the Moon's $g$ on Earth.",

    # --- Physics U03 (3) ---
    "MCQ-P03-02-4": "Rearranging $F=ma$ gives $m=F/a=12/3.0=4.0\\,\\mathrm{kg}$. Option A multiplies $F$ and $a$ instead of dividing, D flips the ratio, and B comes from using $a^{2}$ by mistake.",
    "MCQ-P03-03-3": "Hooke's law in the elastic region is $F=kx$, so $F=400\\times0.0050=2.0\\,\\mathrm{N}$. Option D multiplies $k$ by 200 (dropping the decimal point in $x$), and A divides instead of multiplying.",
    "MCQ-P03-04-3": "For balance the moments on each side must match, so $d=M/F=2.0\\div8.0=0.25\\,\\mathrm{m}$. Option B multiplies instead of dividing, and C squares $d$ in the wrong direction.",

    # --- Physics U08 (1) ---
    "MCQ-P08-01-2": "The mass number minus the proton number gives the neutron count: $A-Z=14-6=8$. Option A simply quotes $Z$, and C quotes $A$ — both are classic confusions between the three nuclear numbers.",

    # --- Physics U10 Mixed revision (10) ---
    "MCQ-PREV-MIX-01": "Average speed is total distance over total time: $v=d/t=150\\div10=15\\,\\mathrm{m/s}$. Option A multiplies instead of dividing, and B flips the ratio, which is why a quick unit check (m÷s = m/s) catches the error.",
    "MCQ-PREV-MIX-05": "Weight follows $W=mg=5\\times10=50\\,\\mathrm{N}$. Option D treats the mass as if it were already the weight, and C multiplies in an extra factor of ten by misreading $g$ as 100.",
    "MCQ-PREV-MIX-06": "Density is mass per unit volume: $\\rho=m/V=200\\div100=2\\,\\mathrm{g/cm^3}$. Option A multiplies instead of dividing, and B just repeats the volume, which is a common copy-the-number slip under time pressure.",
    "MCQ-PREV-MIX-11": "Hooke's law rearranges to $k=F/x=5.0\\div0.10=50\\,\\mathrm{N/m}$. Option A multiplies $F$ by $x$ instead of dividing, and C flips the ratio to $x/F$.",
    "MCQ-PREV-MIX-12": "Pressure is force per unit area: $p=F/A=200\\div4=50\\,\\mathrm{Pa}$. Option A multiplies instead of dividing, and D flips the ratio — unit analysis (N÷m² = Pa) is the fastest check.",
    "MCQ-PREV-MIX-13": "Work done is force times displacement in the direction of the force: $W=Fd=20\\times3=60\\,\\mathrm{J}$. Option A divides instead of multiplying, and D adds the two numbers — both are common slips under time pressure.",
    "MCQ-PREV-MIX-16": "Power is energy transferred per unit time: $P=E/t=600\\div30=20\\,\\mathrm{W}$. Option B multiplies instead of dividing, and A adds the two numbers, neither of which gives units of watts.",
    "MCQ-PREV-MIX-23": "Charge is current times time: $Q=It=2\\times10=20\\,\\mathrm{C}$. Option A divides instead of multiplying, and C adds the two values; only multiplication gives the coulomb (ampere·second).",
    "MCQ-PREV-MIX-24": "Ohm's law rearranges to $R=V/I=12\\div3=4\\,\\Omega$. Option D multiplies instead of dividing, and B flips the ratio — unit analysis (V÷A = Ω) is the quickest check.",
    "MCQ-PREV-MIX-25": "Electrical power is $P=IV=0.50\\times230=115\\,\\mathrm{W}$. Option D doubles instead of halving (forgetting the factor of 0.5), and C adds the voltage to the current, which does not even give power units.",
    "MCQ-PREV-MIX-27": "Carbon-14 means mass number 14 and proton number 6, so neutrons $=A-Z=14-6=8$. Option D quotes $A$ directly, and B quotes $Z$ — both skip the subtraction that defines the neutron count.",

    # --- Maths U00 Foundations (8) ---
    "MCQ-FND-02-1": "Multiply the fraction by 100 to convert to a percentage: $\\tfrac{3}{5}\\times100=60\\%$. Option C (30%) halves the result by mistake, and A (53%) just drops the decimal from the division, a classic reading slip.",
    "MCQ-FND-03-1": "Squaring a negative gives a positive, so $y^{2}=(-3)^{2}=9$, and $9+1=10$. Option B ($-10$) keeps the minus sign incorrectly after squaring, and D ($-8$) adds the 1 to $-9$ (the wrong sign on $y^{2}$).",
    "MCQ-FND-03-2": "Group like terms: $8m+2m=10m$ and $-3n+n=-2n$, giving $10m-2n$. Option B combines $n$ as $-3n-n=-4n$ (flipping the sign of the $+n$), and A treats $mn$ as a single variable, which it is not.",
    "MCQ-FND-03-3": "Subtract 3 from both sides, then divide by 2: $2x=12$, so $x=6$. Option C (7.5) comes from subtracting 3 after dividing (wrong order of operations), and D just divides by $\\tfrac12$ of something, keeping only the constant.",
    "MCQ-FND-04-5": "Substitute $x=-3$: $y=(-3)+5=2$. Option A ($-8$) treats $x+5$ as if it were $x-5$, and B ($-2$) keeps the minus sign on the final 2 by subtracting the wrong way.",
    "MCQ-FND-05-1": "One metre is 100 cm, so $2.4\\,\\mathrm{m}\\times100=240\\,\\mathrm{cm}$. Option C (24) scales by 10 instead of 100 — the metre-to-cm step is always a factor of 100, not 10.",
    "MCQ-FND-05-3": "To convert pm to 24-hour time, add 12 to the hours: $4+12=16$, giving $16{:}15$. Option A (14:15) adds 10 instead of 12, and D just drops the am/pm distinction altogether.",
    "MCQ-FND-05-4": "One litre is 1000 ml, so $3\\,\\mathrm{L}\\times1000=3000\\,\\mathrm{ml}$. Option C (300) scales by 100 instead of 1000, which is the metre-to-cm factor, not the litre-to-ml factor.",
    "MCQ-FND-06-1": "An octagon has 8 sides, because the prefix 'octa-' always means eight (octave, octopus, octet). Option A (7) is a heptagon and C (10) is a decagon — knowing the prefix list makes this instant.",

    # --- Maths U01 Number (2) ---
    "MCQ-NUM-13-1": "A $7\\%$ decrease means the new amount is $100\\%-7\\%=93\\%$ of the old, so the multiplier is $0.93$. Option B (0.07) is the percentage change expressed as a decimal (the loss, not the remaining fraction), and C ($1.07$) is the multiplier for a $7\\%$ increase instead.",
    "MCQ-NUM-16-3": "'$A$ only' is everything in $A$ minus the overlap $A\\cap B$: $n(A)-n(A\\cap B)=20-7=13$. Option B (20) just quotes $n(A)$ without subtracting the overlap, and D (7) quotes the intersection by mistake.",

    # --- Maths U02 Algebra (1) ---
    "MCQ-ALG-02-3": "Expand with FOIL: $(x+4)(x-6)=x^{2}-6x+4x-24=x^{2}-2x-24$. Option A flips the sign of the middle term ($+2x$ instead of $-2x$), and C drops the middle term entirely, which only works if the two constants were opposite in sign.",

    # --- Maths U05 Mensuration (1) ---
    "MCQ-MEN-03-2": "The sector angle over the full-circle angle gives the fraction: $\\tfrac{120}{360}=\\tfrac{1}{3}$. Option A ($\\tfrac23$) is the complementary fraction (what is left of the circle), and D ($\\tfrac12$) assumes 180° without checking the angle.",

    # --- Maths U07 Transformations (2) ---
    "MCQ-TRF-01-1": "A translation by $\\begin{pmatrix}-5\\\\4\\end{pmatrix}$ adds the components to the point: $(2+(-5),-3+4)=(-3,1)$. Option A (7,1) subtracts instead of adding in the $x$-component, and D (7,$-7$) flips both signs.",
    "MCQ-TRF-01-3": "A 90° anticlockwise rotation about the origin maps $(x,y)\\to(-y,x)$, so $(3,-2)\\to(-(-2),3)=(2,3)$. Option A ($-2,-3$) uses the clockwise rule $(y,-x)$, and B is the 180° result.",

    # --- Maths U08 Probability (1) ---
    "MCQ-PROB-01-6": "Complementary probabilities sum to 1, so $P(X')=1-P(X)=1-0.6=0.4$. Option A simply repeats $P(X)$ (missed the complement), and B adds instead of subtracting, giving a value above 1 which is not a valid probability.",

    # --- Maths U09 Statistics (1) ---
    "MCQ-STA-02-3": "The sector fraction of a full turn gives the fraction of the sample: $\\tfrac{100}{360}\\times90=25$ people. Option A (100) quotes the angle, not the count; B (3.6) divides the people by the degrees, which is dimensionally the wrong way round.",
}

BUNDLES_TOUCHED = set()
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
updated = 0; skipped = 0; missing = []

import glob
for b_path in sorted(glob.glob(os.path.join(ROOT, "bundles", "gcse_*.json"))):
    if ".bak_" in b_path: continue
    bundle = json.load(open(b_path))
    changed_here = False
    pre_mcq = sum(len(lv.get("mcq") or []) for lv in bundle.values() if isinstance(lv, dict))
    for lk, lesson in bundle.items():
        if not isinstance(lesson, dict): continue
        for mcq in lesson.get("mcq") or []:
            if not isinstance(mcq, dict): continue
            mid = mcq.get("id","")
            if mid in EXPL:
                cur = mcq.get("explanation") or ""
                if isinstance(cur, str) and len(cur.strip()) >= 40:
                    skipped += 1
                    continue
                if not changed_here:
                    shutil.copyfile(b_path, b_path + f".bak_polish_mcq_{stamp}")
                    changed_here = True
                mcq["explanation"] = EXPL[mid]
                updated += 1
                BUNDLES_TOUCHED.add(os.path.basename(b_path))
    if changed_here:
        post_mcq = sum(len(lv.get("mcq") or []) for lv in bundle.values() if isinstance(lv, dict))
        assert pre_mcq == post_mcq, f"MCQ drift in {b_path}"
        with open(b_path, "wb") as f:
            f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))

# Verifica cuáles IDs no se encontraron
found_ids = set()
for b_path in sorted(glob.glob(os.path.join(ROOT, "bundles", "gcse_*.json"))):
    if ".bak_" in b_path: continue
    bundle = json.load(open(b_path))
    for lk, lesson in bundle.items():
        if not isinstance(lesson, dict): continue
        for mcq in lesson.get("mcq") or []:
            if isinstance(mcq, dict) and mcq.get("id") in EXPL:
                found_ids.add(mcq["id"])
missing = sorted(set(EXPL.keys()) - found_ids)
print(f"Resumen: {updated} MCQ actualizados, {skipped} ya largos, {len(missing)} IDs no encontrados")
if missing: print("MISSING:", missing)
print(f"Bundles tocados: {len(BUNDLES_TOUCHED)}")
for b in sorted(BUNDLES_TOUCHED): print(f"  {b}")
