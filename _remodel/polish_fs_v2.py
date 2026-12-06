# Pulido comercial — reescritura narrativa de 23 full_solution cortos en exam_questions
import os, json, shutil, sys
from datetime import datetime
ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

FS = {
    # --- Physics U04 Energy, Work and Power (6) ---
    "EXAM-P04-01-2": (
        "Conservation of energy is the key: the 4000 J supplied must appear somewhere, so the energy not transferred usefully equals input minus useful output, which gives $4000-3000=1000\\,\\mathrm{J}$. That missing energy ends up in the surroundings mostly as internal (thermal) energy, because friction in the motor and cable raises their temperature (a smaller amount leaves as sound). For the redesigned winch the arithmetic shrinks to $3200-3000=200\\,\\mathrm{J}$, so now only one fifth as much energy is spread elsewhere for the same 3000 J of useful work. The redesign is more efficient because less waste thermal energy is produced, and conservation still holds explicitly: $3000+200=3200\\,\\mathrm{J}$."),
    "EXAM-P04-02-2": (
        "The first step is to pick the right force. The cable pulls straight up and the beam rises straight up, so force and displacement lie along the same line and $W=Fd$ applies without any angle correction. The constant-speed condition tells us the net force is zero, which means tension and weight balance exactly, so the tension providing the useful work is $1470\\,\\mathrm{N}$. The work done is then $W=1470\\,\\mathrm{N}\\times6.0\\,\\mathrm{m}=8820\\,\\mathrm{J}$. The answer carries the joule as its unit because a newton acting over a metre is defined as a joule, and at constant speed no energy is wasted as kinetic energy change."),
    "EXAM-P04-03-1": (
        "Kinetic energy follows $E_k=\\tfrac12 m v^{2}$, so for the original speed $E_k=\\tfrac12\\times2.0\\times5.0^{2}=\\tfrac12\\times2.0\\times25.0=25.0\\,\\mathrm{J}$. When the speed doubles to $10.0\\,\\mathrm{m/s}$ the new value is $E_k=\\tfrac12\\times2.0\\times10.0^{2}=\\tfrac12\\times2.0\\times100=100.0\\,\\mathrm{J}$. Comparing them directly, $100.0/25.0=4$, so the kinetic energy has grown by a factor of 4. The pattern makes sense because mass enters the formula linearly but speed enters squared: doubling $v$ multiplies $v^{2}$ by $2^{2}=4$, exactly the factor the energy grew by. That is why small changes in speed matter far more for braking distances than small changes in mass."),
    "EXAM-P04-04-1": (
        "For part (a) efficiency is defined as useful output divided by total input: $\\dfrac{3000}{5000}=0.6$, which as a percentage is $60\\%$. This tells us $40\\%$ of the supplied energy ends up elsewhere, mostly as heat in the motor and pipes. For part (b) power is energy transferred per unit time, so $P=W/t$ with $W=5000\\,\\mathrm{J}$ (the input, as the question asks for input power) and $t=25\\,\\mathrm{s}$. That gives $P=5000\\div25=200\\,\\mathrm{W}$. The watt is a joule per second, so the unit falls out of the arithmetic automatically. The two results pair naturally: the pump draws 200 W continuously, and three fifths of that (120 W) actually does useful work on the water."),
    "EXAM-P04-04-2": (
        "The total energy input is power × time, because a watt is a joule per second and running at 150 W for 40 s delivers $W=Pt=150\\times40=6000\\,\\mathrm{J}$. For the useful output we take the efficiency as a decimal rather than a percentage: $80\\%=0.80$, so useful energy $=0.80\\times6000=4800\\,\\mathrm{J}$. The remaining 1200 J heats the motor's windings and casing, which is why motors running for long periods need cooling. The order of the calculation matters: compute the input first, then apply efficiency, because efficiency is always defined relative to the input, never the other way around."),
    "EXAM-P04-05-2": (
        "Most power stations use a boiler because they go through the chain fuel → heat → steam → turbine, but a few routes skip the boiler by driving the turbine (or cell) directly. Hydroelectric is one: falling or flowing water pushes directly on the turbine blades, with no steam involved. Wind is another: moving air pushes directly on the blades. Solar photovoltaic cells also qualify, because light itself drives the electrons in the cell with no heat engine in between. For the second part the idea is that not every store traces back to the Sun. Geothermal energy comes from heat still released by radioactive decay deep inside the Earth; nuclear fuel owes its energy to the strong nuclear force locked into uranium that formed in ancient supernovae; tidal energy comes from the Moon's gravitational pull on the oceans. Any one of these three with that reason earns the mark."),

    # --- Physics U06 Waves, Light and Sound (11) ---
    "EXAM-P06-01-1": (
        "The classic trap in part (a) is to divide by the number of crests, but between five crests there are only four complete wavelengths, like four gaps between five fence posts. So $\\lambda=0.40\\,\\mathrm{m}\\div4=0.10\\,\\mathrm{m}$. For frequency, 8.0 complete oscillations in 2.0 s means $f=8.0\\div2.0=4.0\\,\\mathrm{Hz}$ (each oscillation takes 0.25 s). The wave equation $v=f\\lambda$ then gives $v=4.0\\times0.10=0.40\\,\\mathrm{m/s}$. Carrying units through is essential: hertz multiplied by metres gives metres per second, confirming the answer is a speed and catching unit slips before they cost marks."),
    "EXAM-P06-01-2": (
        "Because the string's tension and mass per unit length are unchanged, the wave speed stays fixed at $12\\,\\mathrm{m/s}$. The wave equation $v=f\\lambda$ rearranges to $\\lambda=v/f$, which means wavelength and frequency are inversely linked while $v$ is held fixed. At $20\\,\\mathrm{Hz}$, $\\lambda=12\\div20=0.60\\,\\mathrm{m}$. At $40\\,\\mathrm{Hz}$, $\\lambda=12\\div40=0.30\\,\\mathrm{m}$. The frequency has doubled, and the wavelength has halved from 0.60 m to 0.30 m, which is exactly what inverse proportion predicts. This is why tuning a guitar string (raising $f$) does not change how fast vibrations travel along it — only where the crests sit along the string."),
    "EXAM-P06-02-1": (
        "The dipper sets the frequency at $5.0\\,\\mathrm{Hz}$ and the frequency does not change as the wave moves into shallower water — only the speed does. Using $\\lambda=v/f$ gives $\\lambda_1=0.60\\div5.0=0.12\\,\\mathrm{m}$ in deep water, and $\\lambda_2=0.30\\div5.0=0.060\\,\\mathrm{m}$ in shallow water. The wavelength has halved because the speed has halved. For part (c), when the wave meets the shelf at an angle its leading edge slows down first, which pulls the wavefront round so the ray bends towards the normal. This is why wavefronts end up almost parallel to a gently sloping shore: refraction aligns them with the depth contours."),
    "EXAM-P06-02-2": (
        "The strength of diffraction depends on how the gap width compares with the wavelength, not on the absolute size of the gap. The $0.50\\,\\mathrm{m}$ gap is only $0.50/0.40=1.25$ times the wavelength — comparable to $\\lambda$ — so the wave spreads out strongly on the far side. The $2.0\\,\\mathrm{m}$ gap is $2.0/0.40=5.0$ times the wavelength, too wide for strong spreading, so the wave passes through with its original direction mostly preserved. That is why doorways diffract sound noticeably (sound wavelengths are comparable to door widths) but barely diffract visible light (whose wavelengths are far smaller than any ordinary opening)."),
    "EXAM-P06-03-1": (
        "Angles at a plane mirror are always measured from the normal, so for part (a) the law of reflection gives $r=i=42^\\circ$. For part (b) the incident and reflected rays sit symmetrically on either side of the normal, so the angle between them is twice the angle of incidence: $2\\times42^\\circ=84^\\circ$. For part (c), a plane mirror places the image the same distance behind the mirror as the object is in front, so the image lies $0.65\\,\\mathrm{m}$ behind the surface. That image is virtual because no real light actually reaches the point behind the glass — the rays only appear to diverge from there once their backward extensions are drawn. A screen placed behind the mirror would capture nothing."),
    "EXAM-P06-03-2": (
        "The standard convention is to measure angles from the normal, but the question gives the angle from the mirror's surface instead. Because the normal is perpendicular to the surface, the two measurements add to $90^\\circ$, so $i=90^\\circ-15^\\circ=75^\\circ$. The law of reflection then gives $r=i=75^\\circ$. Reading the question carefully for which reference line is used is essential: a student who forgets the conversion would wrongly write $15^\\circ$ and lose every mark that follows. The safe habit is to sketch the normal at the point of incidence before writing any angle."),
    "EXAM-P06-04-1": (
        "For part (a) Snell's law for light entering the denser block is $n=\\sin i/\\sin r$, with $i=35^\\circ$ in air and $r=22.5^\\circ$ inside the block. Calculating the sines gives $\\sin 35^\\circ\\approx0.5736$ and $\\sin 22.5^\\circ\\approx0.3827$, and dividing gives $n\\approx0.5736/0.3827\\approx1.50$. That value, about three halves, is typical of ordinary glass. For part (b), because $n$ is fixed by the material, Snell's law tells us $\\sin r$ grows in proportion to $\\sin i$, so a larger angle of incidence produces a larger angle of refraction too. But because $n>1$ the refracted ray always bends toward the normal, which keeps $r$ smaller than $i$ for any angle short of grazing incidence."),
    "EXAM-P06-05-2": (
        "Inside the glass the refractive index depends slightly on wavelength: shorter wavelengths see a larger $n$ and bend more. Both rays strike the prism at the same angle but at different frequencies, and because $c=f\\lambda$ a higher frequency means a shorter wavelength, so the higher-frequency ray feels a larger $n$ and bends more. Within the visible spectrum this places higher frequencies toward the violet end and lower frequencies toward the red end, so the higher-frequency ray in the question emerges closer to violet and the lower-frequency ray closer to red. This is why Newton saw red at one end of his spectrum and violet at the other, with the colours in between graded by wavelength."),
    "EXAM-P06-06-1": (
        "All electromagnetic waves travel at $c\\approx3.0\\times10^{8}\\,\\mathrm{m/s}$ in vacuum, so $\\lambda=c/f=(3.0\\times10^{8})\\div(1.0\\times10^{9})=0.30\\,\\mathrm{m}$. A wavelength of about 30 cm sits comfortably in the microwave region: visible light is a few hundred nanometres, infrared is micrometres, microwaves are centimetres to tens of centimetres, and radio waves are metres or longer. This is also the band used by mobile phone masts, Wi-Fi routers and satellite TV, which all operate around a few GHz. Matching the calculated wavelength to the typical scale of each named region is the standard way to identify an unknown wave's band."),
    "EXAM-P06-06-2": (
        "Diagnostic imaging of bone uses X-rays, because they pass through soft tissue but are absorbed by dense bone, creating a shadow image on a detector. Cancer treatment deep inside the body uses gamma radiation, because its even higher energy and shorter wavelength allow it to be focused on a tumour below the skin. Both regions are ionising and damage DNA on prolonged exposure, so precautions are mandatory. For X-rays the dose and number of scans are kept to the minimum needed, other parts of the patient's body are shielded, and the radiographer stands behind lead. For gamma the radioactive source is stored in thick lead shielding when not in use, and during treatment the beam direction and total dose are carefully controlled so that healthy tissue receives as little as possible."),
    "EXAM-P06-07-1": (
        "The echo's $1.0\\,\\mathrm{s}$ measures the total round trip down and back up, so the one-way distance is half of (speed × time): $d=(1500\\times1.0)\\div2=750\\,\\mathrm{m}$. The depth below the submarine is therefore 750 m. For part (b), if the second pulse takes longer to return, that means a longer round-trip path. The speed of sound in seawater has not changed, so the longer time can only be explained by a greater distance travelled: the sea floor must be further below the submarine, which means deeper. The halving step in part (a) is the usual source of lost marks, so the safe habit is to write $2d=v\\times t$ explicitly before solving for $d$."),

    # --- Chemistry U03 Formulas and Amounts (6) ---
    "EXAM-C03-02-1": (
        "The formula $\\mathrm{(NH_{4})_{2}SO_{4}}$ is read in two parts because of the subscript 2 after the bracket. Inside the brackets one $\\mathrm{NH_{4}}$ unit contributes $N+4H=14+4\\times1=18$, and the subscript doubles that to 36. Outside the brackets $S+4O$ contributes $32+4\\times16=32+64=96$. Adding the two gives $M_r=36+96=132$. For part (b), $M_r$ has no unit because it is defined as the ratio of the mass of one formula unit to one twelfth of the mass of a carbon-12 atom, and when you divide a mass by a mass the units cancel. That is why $M_r$ is always quoted as a pure number, even though molar mass $M$ expresses the same figure with $\\mathrm{g/mol}$ attached."),
    "EXAM-C03-02-2": (
        "The equation tells us that 100 g of $\\mathrm{CaCO_{3}}$ gives 56 g of $\\mathrm{CaO}$ and 44 g of $\\mathrm{CO_{2}}$ in the stoichiometric case, so the scale factor for the real reaction is $40\\div100=0.4$. Applying that factor to both products: mass of $\\mathrm{CaO}=0.4\\times56=22.4\\,\\mathrm{g}$ and mass of $\\mathrm{CO_{2}}=0.4\\times44=17.6\\,\\mathrm{g}$. Conservation of mass demands that products and reactants balance, and the check $22.4+17.6=40.0\\,\\mathrm{g}$ confirms the whole starting mass is accounted for. Nothing has been lost because the gas that leaves and the solid that remains together carry away every atom that was in the original calcium carbonate."),
    "EXAM-C03-03-1": (
        "For part (a) the amount is $n=m/M=5.4\\div18=0.30\\,\\mathrm{mol}$. For part (b) each mole contains Avogadro's number ($6.02\\times10^{23}$) of molecules, so molecules $=0.30\\times6.02\\times10^{23}=1.806\\times10^{23}$. Part (c) requires one extra step: the formula $\\mathrm{H_{2}O}$ means every molecule holds two hydrogen atoms, so H atoms $=2\\times1.806\\times10^{23}=3.612\\times10^{23}$. The common slip is to quote the molecule count as the atom count — writing out the formula $\\mathrm{H_{2}O}$ explicitly when making the jump prevents this, because the subscript is what carries the factor of two."),
    "EXAM-C03-03-2": (
        "The sample is given in formula units rather than mass, so the first step is to convert to moles using Avogadro's constant: $n=(1.505\\times10^{23})\\div(6.02\\times10^{23})=0.25\\,\\mathrm{mol}$. The powers of ten cancel, leaving the pure ratio. Mass then follows from $m=n\\times M$, with $M(\\mathrm{CuO})=80\\,\\mathrm{g/mol}$: $m=0.25\\times80=20.0\\,\\mathrm{g}$. Writing the unit $\\mathrm{g/mol}$ with $M$ makes it clear that mol × g/mol gives g, which prevents confusing mass with moles at the end. The intuition is that one quarter of Avogadro's number of formula units is a quarter of a mole, and a quarter of 80 g is 20 g."),
    "EXAM-C03-04-1": (
        "At r.t.p. the molar volume of any gas is $24\\,\\mathrm{dm^3/mol}$ by convention, so $V=n\\times24=0.010\\times24=0.24\\,\\mathrm{dm^3}$. The question asks for $\\mathrm{cm^3}$, and $1\\,\\mathrm{dm^3}=1000\\,\\mathrm{cm^3}$, so $V=0.24\\times1000=240\\,\\mathrm{cm^3}$. The reason for the two-step approach is that the $24\\,\\mathrm{dm^3/mol}$ rule is only quoted in $\\mathrm{dm^3}$, and mixing the units at the start is a common slip that gives an answer off by a factor of 1000. The safe habit is to compute in the units the rule is written for, then convert at the end."),
    "EXAM-C03-05-1": (
        "First convert masses to moles: $n(\\mathrm{N_{2}})=140\\div28=5.0\\,\\mathrm{mol}$ and $n(\\mathrm{H_{2}})=18\\div2=9.0\\,\\mathrm{mol}$. The limiting reagent is found by dividing each amount by its stoichiometric coefficient: $\\mathrm{N_{2}}$ gives $5.0\\div1=5.0$ and $\\mathrm{H_{2}}$ gives $9.0\\div3=3.0$. The smaller ratio belongs to $\\mathrm{H_{2}}$, so $\\mathrm{H_{2}}$ is limiting — it runs out first and caps how much ammonia can form. For part (b), the equation shows 3 mol $\\mathrm{H_{2}}$ makes 2 mol $\\mathrm{NH_{3}}$, so $n(\\mathrm{NH_{3}})=2\\times(9.0/3)=6.0\\,\\mathrm{mol}$, and $m(\\mathrm{NH_{3}})=6.0\\times17=102\\,\\mathrm{g}$. The conservation check adds the leftover $\\mathrm{N_{2}}$ ($5.0-3.0=2.0\\,\\mathrm{mol}$, i.e. $2.0\\times28=56\\,\\mathrm{g}$) to the ammonia produced: $56+102=158\\,\\mathrm{g}$, matching the $140+18$ originally mixed."),
}

BUNDLES = [
    "gcse_ciencias_phys__U04_Energy_Work_and_Power.json",
    "gcse_ciencias_phys__U06_Waves_Light_and_Sound.json",
    "gcse_ciencias_chem__U03_Formulas_and_Amounts.json",
]

stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
updated = 0; skipped = 0; not_found = 0
for b_rel in BUNDLES:
    b_path = os.path.join(ROOT, "bundles", b_rel)
    bak = b_path + f".bak_polish_fs_{stamp}"
    shutil.copyfile(b_path, bak)
    bundle = json.load(open(b_path))
    pre_lessons = sum(1 for v in bundle.values() if isinstance(v, dict))
    pre_eq = sum(len(lv.get("exam_questions") or []) for lv in bundle.values() if isinstance(lv, dict))
    for lk, lesson in bundle.items():
        if not isinstance(lesson, dict): continue
        for q in lesson.get("exam_questions") or []:
            qid = q.get("id","")
            if qid in FS:
                cur = q.get("full_solution")
                if isinstance(cur, str) and len(cur) >= 200:
                    print(f"  SKIP {qid}: already long ({len(cur)} chars)"); skipped += 1; continue
                q["full_solution"] = FS[qid]; updated += 1
                print(f"  OK   {qid}: {len(cur) if isinstance(cur,str) else 0} -> {len(FS[qid])}")
    # verifica
    post_lessons = sum(1 for v in bundle.values() if isinstance(v, dict))
    post_eq = sum(len(lv.get("exam_questions") or []) for lv in bundle.values() if isinstance(lv, dict))
    assert pre_lessons == post_lessons, f"lesson count drift {b_rel}"
    assert pre_eq == post_eq, f"eq count drift {b_rel}"
    with open(b_path, "wb") as f:
        f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))

# Verifica que todos los IDs se encontraron
for qid in FS:
    found = False
    for b_rel in BUNDLES:
        b_path = os.path.join(ROOT, "bundles", b_rel)
        bundle = json.load(open(b_path))
        for lk, lesson in bundle.items():
            if not isinstance(lesson, dict): continue
            for q in lesson.get("exam_questions") or []:
                if q.get("id") == qid:
                    found = True
                    # verificar que la nueva FS se escribió
                    if q.get("full_solution") != FS[qid]:
                        if len(q.get("full_solution") or "") >= 200:
                            pass  # ya estaba largo, OK
                        else:
                            print(f"  !!! {qid}: NO escribió FS nueva")
                    break
        if found: break
    if not found:
        print(f"  !!! {qid}: NO encontrado en ningún bundle"); not_found += 1

print(f"\nResumen: {updated} actualizados, {skipped} ya tenían FS>=200, {not_found} no encontrados")
