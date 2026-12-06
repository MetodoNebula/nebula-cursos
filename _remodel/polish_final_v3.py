# Último pulido: 13 provenance + 6 reasoning expandidos + 23 FS Phys exam
import os, json, shutil, glob, collections
from datetime import datetime
ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

# ============ 1) Provenance a rellenar ============
PROV_FILL = {
    # Chem U05 Chemical Energetics
    "EXAM-C05-01-1": "GENERATED_EXERCISE", "EXAM-C05-01-2": "GENERATED_EXERCISE",
    "EXAM-C05-02-1": "GENERATED_EXERCISE", "EXAM-C05-02-2": "GENERATED_EXERCISE",
    "EXAM-C05-02-3": "GENERATED_EXERCISE", "EXAM-C05-03-1": "GENERATED_EXERCISE",
    "EXAM-C05-03-2": "GENERATED_EXERCISE",
    # Phys U02 Mass Weight and Density
    "EXAM-P02-01-1": "GENERATED_EXERCISE", "EXAM-P02-01-2": "GENERATED_EXERCISE",
    "EXAM-P02-02-1": "GENERATED_EXERCISE", "EXAM-P02-02-2": "GENERATED_EXERCISE",
    "EXAM-P02-03-1": "GENERATED_EXERCISE", "EXAM-P02-03-2": "GENERATED_EXERCISE",
}

# ============ 2) Reasoning expansions ============
REASONING = {
    "WE-C03-03-2": "The question gives $n$ and asks for $m$, so start from $n=m/M$ and rearrange to make $m$ the subject by multiplying both sides by $M$: $m=n\\times M$. This is the standard route whenever the amount and the molar mass are known and the mass is wanted; it saves a step compared with solving the original equation on a case-by-case basis.",
    "WE-C03-04-1": "Because r.t.p. fixes the molar volume at $24\\,\\mathrm{dm^3/mol}$, the amount in moles multiplied by this fixed constant gives the volume directly: $V=n\\times24$. No rearrangement is needed here, because the formula is already in the form that returns the volume from the moles.",
    "WE-P04-04-1": "Power is defined as the rate at which energy is transferred, so the formula $P=W/t$ follows from dividing the total work (or energy) by the time taken. Substituting the given 600 J and 20 s gives the rate at which the motor is doing work. The units work out automatically: joules divided by seconds equals watts.",
    "WE-P06-04-2": "Snell's law for light passing from air into the block takes the form $n=\\sin i/\\sin r$, where $i$ is the angle of incidence (in air) and $r$ is the angle of refraction (in the block). Substituting $45^\\circ$ for $i$ and $30^\\circ$ for $r$ and dividing the two sines gives the refractive index directly, with no further rearrangement needed.",
    "WE-P06-06-2": "The three EM-wave quantities are linked by $c=f\\lambda$, where $c$ is the speed of light and is the same for every electromagnetic wave in vacuum. The question gives $c$ and $f$ and asks for $\\lambda$, so rearrange by dividing both sides by $f$: $\\lambda=c/f$. The large powers of ten cancel partly, leaving a wavelength on a comfortable length scale.",
    "WE-P06-07-2": "The pulse covers the round-trip distance $2d$ (down to the floor and back up) at the given speed of sound, so travel time equals distance divided by speed: $2d=vt$, which rearranges to $t=2d/v$. The factor of two is the usual source of lost marks, so writing the round-trip distance first makes the halving explicit.",
}

# ============ 3) 23 Physics exam full_solution rewrites ============
FS_PHYS = {
    "EXAM-P03-03-2": "For part (a), the straight region obeys Hooke's law $F=kx$, so the spring constant is $k=F/x=10.0\\div0.050=200\\,\\mathrm{N/m}$. For part (b), if proportionality still held at $x=0.080\\,\\mathrm{m}$, the load would be $F=kx=200\\times0.080=16.0\\,\\mathrm{N}$. The measured load is only $14.0\\,\\mathrm{N}$, which is less than the predicted $16.0\\,\\mathrm{N}$, so the extension needed less force than straight-line proportionality demands. That is exactly what the curved region of the graph looks like: the spring has become easier to stretch. The point at $x=0.080\\,\\mathrm{m}$ therefore lies beyond the limit of proportionality.",
    "EXAM-P03-05-1": "The plumb-line method works because gravity acts vertically through the centre of gravity, so a freely suspended object settles with the centre of gravity directly below the pivot. Step 1: push a pin through a small hole near one edge, let the lamina hang freely, and wait until it stops swinging. Step 2: hang a plumb line (a weight on a string) from the same pin; gravity pulls the string into a vertical line, and the centre of gravity must lie along this line. Mark the line on the lamina. Step 3: repeat from a second hole in a different position: a second vertical line, also passing through the centre of gravity, is drawn. The centre of gravity is the point where the two lines intersect. A third hole at yet another position gives a third line as a check: all three should meet at one point.",
    "EXAM-P03-05-2": "The van's stability depends on how far it can tilt before the vertical line through its centre of gravity falls outside its base of support (the footprint of the wheels). For the low-stacked load, the centre of gravity sits near floor level, so the van has to tip through a large angle before that vertical line leaves the base. For the roof-stacked load the centre of gravity is high, and a much smaller tilt is enough to push the vertical past the edge of the base. Cornering tilts the van, so the roof-stacked van is far closer to the toppling threshold at the same cornering speed. The total mass is the same in both cases; the stability difference comes entirely from the height of the centre of gravity, not the amount of load.",
    "EXAM-P05-02-1": "For part (a) the pressure rises, as the fixed volume cannot absorb the extra motion of the heated gas. For part (b), heating increases the average kinetic energy of the gas particles, so their average speed rises. Faster particles do two things at the walls: they hit with more force per collision (because they carry more momentum), and they hit more frequently (because they travel from wall to wall more quickly). Pressure is defined as the time-averaged force per unit area on the wall, so a bigger force per collision plus more collisions per second together give a bigger pressure. The fixed volume is essential to the argument, because it prevents the particles from spreading out, which would otherwise offset the extra collisions.",
    "EXAM-P05-05-2": "For part (a), the student is not correct. For part (b), convection requires bulk movement of matter: a warmer, less dense region of fluid must rise while cooler, denser fluid sinks to replace it, carrying thermal energy with it. In a solid, the particles are locked into fixed positions by strong forces between them, and they can only vibrate about those positions, not flow past one another. No region of the solid can travel to a new place, so the bulk motion that convection requires simply cannot happen. For part (c), the mechanism in the metal block is conduction: vibration energy is passed from one fixed particle to the next, and in a metal the delocalised (sea-of) electrons carry much of the energy too, which is why metals conduct heat so well.",
    "EXAM-P07-01-1": "For part (a) the magnetic rule is: like poles repel, unlike poles attract. For part (b), the first magnet's north pole faces the second magnet's south pole. A north and a south are unlike poles, so by the rule they attract each other and the magnets pull together. For part (c), the second magnet has been turned round, so both north poles now face each other. Two norths are like poles, so by the same rule they repel and the magnets push apart. The whole question tests one rule three ways: once as a statement, once applied to an unlike pair, once applied to a like pair. The underlying reason is that the magnetic field lines of unlike poles join up smoothly while those of like poles bulge away from each other.",
    "EXAM-P07-03-1": "For part (a), convert hours to seconds using $1\\,\\mathrm{h}=3600\\,\\mathrm{s}$, so $1.5\\,\\mathrm{h}=1.5\\times3600=5400\\,\\mathrm{s}$. The time must be in seconds because the ampere is a coulomb per second, so mixing hours and seconds would give the wrong units. For part (b), charge is current times time: $Q=It=0.40\\times5400=2160\\,\\mathrm{C}$ (often quoted as about $2200\\,\\mathrm{C}$). A quick dimensional check: $2160\\,\\mathrm{C}\\div5400\\,\\mathrm{s}=0.40\\,\\mathrm{A}$, matching the given current. For part (c), the charger supplies d.c. because a battery can only be charged by current flowing through it in one direction (recovering the chemical reaction); an a.c. current would reverse every cycle and undo its own effect, so no net charge would be stored.",
    "EXAM-P07-04-1": "For part (a), the energy transferred by the battery to a passing charge is $E=VQ$, where $V$ is the e.m.f. and $Q$ is the charge, so $E=10\\,\\mathrm{V}\\times4.0\\,\\mathrm{C}=40\\,\\mathrm{J}$. For part (b), in a series circuit the source voltage is shared between the components, so the p.d. across lamp B is simply $V_{\\text{total}}-V_A=10-6.5=3.5\\,\\mathrm{V}$. For part (c), the energy transferred to each lamp by the same 4.0 C of charge is its own p.d. times that charge: energy to B $=3.5\\times4.0=14\\,\\mathrm{J}$, energy to A $=6.5\\times4.0=26\\,\\mathrm{J}$, which together sum to $14+26=40\\,\\mathrm{J}$, matching the total from part (a). The three parts check each other: the p.d.s add to the source voltage, and the energies, at the same charge, add to the battery's total energy output.",
    "EXAM-P07-04-2": "For part (a), e.m.f. is the energy per unit charge given to the charge by the source (battery, cell, generator); p.d. is the energy per unit charge taken from the charge by a component (resistor, lamp, motor). Both are energy per unit charge and both are measured in volts, but they refer to opposite sides of the energy transfer. For part (b), a voltmeter is connected in parallel across the resistor, as a separate branch between the two ends of the component. It does not interrupt the current through the resistor because the resistor's own wire is still in place; the voltmeter's very high resistance means almost no extra current is drawn down its branch. For part (c), the student is wrong because current depends on the resistance in each circuit too: $I=V/R$. A $12\\,\\mathrm{V}$ battery feeding a very large resistance can easily deliver less current than a $1.5\\,\\mathrm{V}$ torch feeding a very small one.",
    "EXAM-P07-06-1": "For part (a), electrical power is $P=IV$, so $I=P/V=2300\\div230=10\\,\\mathrm{A}$. For part (b), Ohm's law gives $R=V/I=230\\div10=23\\,\\Omega$ (equivalently $R=V^2/P=230^2/2300=23\\,\\Omega$). For part (c), convert 30 minutes to $0.50\\,\\mathrm{h}$ and multiply by the power in kilowatts: $E=P\\times t=2.3\\,\\mathrm{kW}\\times0.50\\,\\mathrm{h}=1.15\\,\\mathrm{kW\\,h}$. For part (d), the cost is energy in kW h times the unit price: $1.15\\times\\pounds 0.30=\\pounds 0.345$ (about 35 p). A quick consistency check: $I^2R=10^2\\times23=2300\\,\\mathrm{W}$, matching the rated power from the data sheet, which confirms the earlier current and resistance.",
    "EXAM-P07-08-2": "For part (a), parallel resistors combine as reciprocals: $1/R_{\\text{total}}=1/6.0+1/3.0$. Finding a common denominator gives $1/R_{\\text{total}}=1/6.0+2/6.0=3/6.0=1/2.0$, so $R_{\\text{total}}=2.0\\,\\Omega$. The equivalent resistance is smaller than either branch, as it should be for a parallel combination (two paths carry more current than one). For part (b), each branch sits across the full $9.0\\,\\mathrm{V}$ because they are in parallel, so $I_1=9.0\\div6.0=1.5\\,\\mathrm{A}$ and $I_2=9.0\\div3.0=3.0\\,\\mathrm{A}$. For part (c), the total current drawn from the supply is the sum at the junction: $1.5+3.0=4.5\\,\\mathrm{A}$. This matches $9.0\\div R_{\\text{total}}=9.0\\div2.0=4.5\\,\\mathrm{A}$ obtained directly from the equivalent resistance, confirming the junction law and the parallel-combination rule at once.",
    "EXAM-P07-09-1": "For part (a), when the live wire touches the metal case, the earth wire provides a direct, low-resistance path from the case all the way to the ground. Current flows from the live wire, through the contact point, into the case, along the earth wire and down to ground. For part (b), the earth wire's resistance is very small, so by Ohm's law a very small resistance with mains voltage across it gives a very large current, well above the fuse's rated value. For part (c), this large fault current blows the fuse (or trips the circuit breaker) almost instantly, cutting the mains supply before a user has time to touch the case. Once the supply is disconnected the case is no longer live, and a user touching it afterwards receives no shock because there is nothing to push current through them.",
    "EXAM-P07-10-1": "Three factors affect the induced e.m.f. in a coil. First, the speed of relative motion (or the rate of change of the field): a faster change means the magnetic flux through the coil is changing more quickly, and induced e.m.f. depends on the rate of flux change. Second, the strength of the magnetic field: a stronger field means that the same movement produces a bigger change in flux, so a bigger e.m.f. is induced. Third, the number of turns on the coil: each turn has its own e.m.f. induced in it, and the turns act in series, so the total induced e.m.f. adds up. Increasing any of the three increases how quickly (or by how much) the magnetic flux linking the coil is changing, and the induced e.m.f. grows accordingly.",
    "EXAM-P07-11-1": "For part (a), the field of a long straight wire is a set of concentric circles centred on the wire, lying in a plane perpendicular to the wire's axis. The direction of the circles follows the right-hand grip rule: thumb along the current, fingers curl along the field. For part (b), outside a solenoid the field pattern is almost identical to a bar magnet's: field lines emerge from one end (its N pole), curve round the outside and re-enter at the other end (its S pole). The difference from a real bar magnet is that inside the solenoid the field runs nearly straight along the axis, whereas inside a bar magnet it passes through the atoms of the material. For part (c), reversing the current reverses the direction of every field circle (again by the right-hand rule), so the end that was previously the N pole becomes the S pole and vice versa.",
    "EXAM-P07-12-1": "For part (a), the transformer equation $V_p/V_s=N_p/N_s$ rearranges to $V_s=V_p\\times N_s/N_p=230\\times50\\div1150=10\\,\\mathrm{V}$. For part (b), this is a step-down transformer because the secondary has fewer turns than the primary ($50<1150$), and the secondary voltage is smaller than the primary voltage ($10<230$). Both signs of 'step-down' are present in the data: the turns ratio and the voltage ratio point the same way. A quick check: $230\\div10=23$ and $1150\\div50=23$ — the same ratio on both sides, exactly as the transformer equation demands. In a real transformer this step-down is achieved by electromagnetic induction between the two coils, with the lower-voltage side carrying the correspondingly larger current.",
    "EXAM-P08-03-2": "For part (a), the source is alpha. For part (b), the key clue is the first drop: paper alone takes the reading from 280 counts/min down to 35 counts/min, a reduction of about $87.5\\%$. Only alpha radiation is absorbed that strongly by paper — beta needs a few mm of aluminium and gamma needs a thick lead sheet. The residual 30-35 counts/min after paper is essentially background; adding 3 mm of aluminium produces only a tiny further change (35 to 30 counts/min), consistent with there being no significant beta or gamma left to absorb. For part (c), a thick lead sheet would make almost no additional difference: since the emission is alpha, it was already stopped by paper, and lead stops the same radiation it has already stopped, giving essentially the same background-level reading.",
    "EXAM-P08-04-2": "For part (a), an alpha particle is $^{4}_{2}\\mathrm{He}$, so the parent loses 4 from its mass number and 2 from its proton number: $A$ drops from 226 to 222 and $Z$ drops from 88 to 86. Writing it out: $^{226}_{88}\\mathrm{Ra}\\rightarrow\\ ^{222}_{86}\\mathrm{Rn}+{}^{4}_{2}\\mathrm{He}$. Both $A$ and $Z$ change in this decay. The check is conservation: $222+4=226$ nucleons and $86+2=88$ protons on each side. For part (b), a gamma ray carries no mass and no charge, so the nucleus loses energy but not nucleons or protons: $^{60}_{28}\\mathrm{Ni}^{*}\\rightarrow\\ ^{60}_{28}\\mathrm{Ni}+\\gamma$. Neither $A$ nor $Z$ changes; the only difference between the two sides is the excited state marked by the asterisk.",
    "EXAM-P08-04-3": "For part (a), the half-life is the time it takes the count rate to halve. From the table, 400 counts/min at $t=0$ drops to 200 counts/min at $t=10$ min — that is one halving, so the half-life is $10\\,\\mathrm{min}$. The next pair, 200 at $t=10$ to 100 at $t=20$, is another halving in the same 10 min, which confirms the figure. For part (b), count the halvings required to go from 400 to 25: $400\\rightarrow200\\rightarrow100\\rightarrow50\\rightarrow25$ is four halvings. Four half-lives at 10 min each gives $4\\times10=40\\,\\mathrm{min}$. The numerical check is $400\\div2^{4}=400\\div16=25$ counts/min, exactly the target, so four half-lives is right.",
    "EXAM-P08-05-1": "Each application is matched to the radiation whose penetration and ionising ability fit the job. For part (a), a household smoke alarm uses alpha because its strong, short-range ionisation inside the detection chamber is interrupted easily by smoke particles, which is what triggers the alarm — a more penetrating radiation would be barely affected by smoke. For part (b), sterilisation of sealed surgical instruments uses gamma because its high penetration passes through the packaging and reaches bacteria throughout the tools, killing them without opening the seal. For part (c), treating a tumour deep inside the body uses gamma for the same penetration reason: alpha and beta would be absorbed by the skin and surrounding tissue long before reaching the tumour, whereas gamma can be focused on it from outside the body.",
    "EXAM-P09-01-1": "For part (a), all eight planets orbit the Sun directly — that is the first of the three planet criteria. For part (b), Earth's immediate neighbours in the fixed order Mercury, Venus, Earth, Mars, Jupiter are Venus (closer to the Sun than Earth) and Mars (farther from the Sun than Earth). This order is set by orbital distance from the Sun; Mercury is closer still and Jupiter is farther still, but they are not Earth's immediate neighbours. For part (c), Ceres orbits the Sun directly and is massive enough to be round, so it passes two of the three planet criteria, but it has not cleared its orbital neighbourhood of similar-sized bodies in the main asteroid belt. Failing that third criterion places it in the dwarf-planet category — the same classification as Pluto.",
    "EXAM-P09-01-2": "For part (a), orbiting the Sun directly and being round (massive enough for its own gravity to make it near-spherical) are two of the three planet criteria, and Pluto meets both. For part (b), the missing criterion is clearing its orbital neighbourhood of other similarly sized bodies. Pluto shares the Kuiper belt with many icy bodies of comparable size, including Eris, Haumea and Makemake, so it fails this third test. A full planet must pass all three criteria; passing two out of three is not enough. Pluto's case shows that 'round' and 'orbits the Sun directly' do not by themselves make something a planet, which is exactly why the 2006 reclassification moved Pluto into the new dwarf-planet category together with Ceres and others.",
    "EXAM-P09-02-1": "For part (a), a light-year is the distance light travels in one year, so a light travel time of 6.4 years corresponds to a distance of $6.4$ light-years. For part (b), convert the travel time to seconds first: $t=6.4\\times3.156\\times10^{7}\\approx2.02\\times10^{8}\\,\\mathrm{s}$. Then multiply by the speed of light: distance $=c\\times t=3.0\\times10^{8}\\times2.02\\times10^{8}\\approx6.06\\times10^{16}\\,\\mathrm{m}$. For part (c), a light-year is defined as a speed (the speed of light) multiplied by a time (one year), and speed times time equals distance, so a light-year measures a length. The 'year' in the name refers to how the distance is defined, not to what it measures. A light signal does not take one light-year to travel one light-year — it travels one light-year in one year of time.",
    "EXAM-P09-02-2": "For part (a), convert the period to seconds: $T=29.5\\times3.156\\times10^{7}\\approx9.31\\times10^{8}\\,\\mathrm{s}$. For an approximately circular orbit, orbital speed is circumference over period: $v=2\\pi r/T=(2\\pi\\times1.43\\times10^{12})\\div(9.31\\times10^{8})\\approx9.6\\times10^{3}\\,\\mathrm{m/s}$. A consistency check: $v\\times T\\approx9.6\\times10^{3}\\times9.31\\times10^{8}\\approx8.9\\times10^{12}\\,\\mathrm{m}$, which matches $2\\pi r\\approx8.99\\times10^{12}\\,\\mathrm{m}$ to within rounding. For part (b), Saturn's $\\sim9.6\\times10^{3}\\,\\mathrm{m/s}$ is smaller than Earth's $\\sim3.0\\times10^{4}\\,\\mathrm{m/s}$. The reason is that the Sun's gravitational pull falls off with distance, and Saturn is much farther from the Sun than Earth, so the gravitational force it feels is weaker. A weaker centripetal force can only hold a slower-moving planet in a circular orbit at that radius, and Saturn moves at the lower speed its weaker tether permits.",
}

def text_of(x):
    if x is None: return ""
    if isinstance(x, str): return x
    if isinstance(x, (list, tuple)): return "\n".join(text_of(e) for e in x)
    if isinstance(x, dict): return "\n".join(text_of(v) for v in x.values())
    return str(x)

stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
prov_done = 0; reas_done = 0; fs_done = 0
touched_bundles = set()

for b in sorted(glob.glob(os.path.join(ROOT, "bundles", "gcse_*.json"))):
    if ".bak_" in b: continue
    bundle = json.load(open(b))
    changed = False
    pre_counts = {
        "lessons": sum(1 for v in bundle.values() if isinstance(v, dict)),
        "exam": sum(len(lv.get("exam_questions") or []) for lv in bundle.values() if isinstance(lv, dict)),
        "worked": sum(len(lv.get("worked_examples") or []) for lv in bundle.values() if isinstance(lv, dict)),
    }
    for lk, lesson in bundle.items():
        if not isinstance(lesson, dict): continue
        # provenance
        for q in lesson.get("exam_questions") or []:
            if not isinstance(q, dict): continue
            qid = q.get("id","")
            if qid in PROV_FILL:
                if not (q.get("provenance") or q.get("source") or q.get("origin")):
                    if not changed:
                        shutil.copyfile(b, b + f".bak_polish_final_{stamp}"); changed = True
                    q["provenance"] = PROV_FILL[qid]
                    prov_done += 1
            # FS Phys
            if qid in FS_PHYS:
                cur = text_of(q.get("full_solution"))
                if len(cur) < 200:
                    if not changed:
                        shutil.copyfile(b, b + f".bak_polish_final_{stamp}"); changed = True
                    q["full_solution"] = FS_PHYS[qid]
                    fs_done += 1
        # reasoning WE
        for we in lesson.get("worked_examples") or []:
            if not isinstance(we, dict): continue
            wid = we.get("id","")
            if wid in REASONING:
                r_now = text_of(we.get("reasoning")).strip()
                if 0 < len(r_now) < 60:
                    if not changed:
                        shutil.copyfile(b, b + f".bak_polish_final_{stamp}"); changed = True
                    we["reasoning"] = REASONING[wid]
                    reas_done += 1
    if changed:
        post_counts = {
            "lessons": sum(1 for v in bundle.values() if isinstance(v, dict)),
            "exam": sum(len(lv.get("exam_questions") or []) for lv in bundle.values() if isinstance(lv, dict)),
            "worked": sum(len(lv.get("worked_examples") or []) for lv in bundle.values() if isinstance(lv, dict)),
        }
        assert pre_counts == post_counts, f"drift in {b}: {pre_counts} vs {post_counts}"
        with open(b, "wb") as f:
            f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))
        touched_bundles.add(os.path.basename(b))

# Verifica que todos los IDs se actualizaron
missing_prov_ids = []; missing_reas_ids = []; missing_fs_ids = []
for b in sorted(glob.glob(os.path.join(ROOT, "bundles", "gcse_*.json"))):
    if ".bak_" in b: continue
    bundle = json.load(open(b))
    for lk, lesson in bundle.items():
        if not isinstance(lesson, dict): continue
        for q in lesson.get("exam_questions") or []:
            if isinstance(q, dict):
                qid = q.get("id","")
                if qid in PROV_FILL and not (q.get("provenance") or q.get("source") or q.get("origin")):
                    missing_prov_ids.append(qid)
                if qid in FS_PHYS and len(text_of(q.get("full_solution"))) < 200:
                    missing_fs_ids.append(qid)
        for we in lesson.get("worked_examples") or []:
            if isinstance(we, dict):
                wid = we.get("id","")
                if wid in REASONING and len(text_of(we.get("reasoning")).strip()) < 60:
                    missing_reas_ids.append(wid)

print(f"\nResumen:")
print(f"  Provenance rellenada: {prov_done}/{len(PROV_FILL)}")
print(f"  Reasoning expandido:  {reas_done}/{len(REASONING)}")
print(f"  FS Physics reescrito: {fs_done}/{len(FS_PHYS)}")
print(f"  Bundles tocados: {len(touched_bundles)}")
if missing_prov_ids: print(f"  !! provenance pendiente: {missing_prov_ids}")
if missing_reas_ids: print(f"  !! reasoning pendiente: {missing_reas_ids}")
if missing_fs_ids: print(f"  !! fs pendiente: {missing_fs_ids}")
