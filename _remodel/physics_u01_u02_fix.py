"""Añade full_solution a las 19 preguntas de examen de Physics U01 (13) y U02 (6).

Modelos de respuesta redactados para mapear uno-a-uno con los mark scheme
bullets existentes, en el mismo estilo de las unidades ya completas (U05, U07).

Preserva:
  - orden de las claves del JSON
  - todos los demás campos de cada pregunta
  - el resto del bundle sin cambios

Crea un backup del bundle entero antes de tocar.
"""
import json
import os
import shutil
from datetime import datetime

ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

FULL_SOLUTIONS = {
    # U01 Measurement and Motion ------------------------------------------
    "EXAM-MOTION-01-1": (
        "Release the bob from a small displacement so the swing is a true pendulum motion, "
        "and have a stopwatch ready. Fix a reference line (a card or marker) at the lowest "
        "point of the swing, and start the stopwatch each time the bob crosses this line "
        "moving in the same direction. One complete oscillation is a full there-and-back "
        "swing — from the reference line, out to one side, back through the line, out to "
        "the other side, and back to the reference line again. Instead of timing just one "
        "oscillation, time several in a row (say, 20) to spread the start/stop error. "
        "Repeat the complete measurement a few times and take the mean total time "
        "$\\bar{t}$. The period is then $T=\\bar{t}\\div n$, where $n$ is the number of "
        "oscillations counted, in seconds."
    ),
    "EXAM-MOTION-01-2": (
        "(a) The numbered marks are $10\\,\\mathrm{cm^3}$ apart and the gap is divided into "
        "five equal small divisions, so each small division represents "
        "$10\\div5=2\\,\\mathrm{cm^3}$. "
        "(b) Reading from the bottom of the meniscus, it lies level with the second small "
        "division above the $30\\,\\mathrm{cm^3}$ mark, so the volume is "
        "$30+2\\times2=34\\,\\mathrm{cm^3}$. "
        "(c) The smallest division on the scale is $2\\,\\mathrm{cm^3}$, so the cylinder "
        "cannot resolve finer than that. A reading of $34.25\\,\\mathrm{cm^3}$ claims a "
        "precision of $0.01\\,\\mathrm{cm^3}$ that the instrument does not support."
    ),
    "EXAM-MOTION-01-3": (
        "(a) The digital timer triggered by two light gates is the better choice. Human "
        "reaction time when operating a hand stopwatch is roughly $0.2$–$0.3\\,\\mathrm{s}$, "
        "which is comparable to the whole interval being measured ($0.25\\,\\mathrm{s}$), so "
        "hand timing would change the measured result by a large fraction of itself. Light "
        "gates trigger the timer electronically, so this reaction-time error is removed. "
        "(b) Any one reproducible detail — for example, the exact separation of the two "
        "light gates along the track, or a statement of which gate starts the timer and "
        "which gate stops it."
    ),
    "EXAM-MOTION-02-1": (
        "(a) Only the walking legs contribute to distance walked: "
        "$5.0+4.0=9.0\\,\\mathrm{km}$. "
        "(b) The total time includes the rest: $1.0+1.0+1.0=3.0\\,\\mathrm{h}$. "
        "(c) Average speed is total distance divided by total time: "
        "$v=9.0\\div3.0=3.0\\,\\mathrm{km/h}$."
    ),
    "EXAM-MOTION-02-2": (
        "(a) Total distance (a scalar that just adds) is $240+90=330\\,\\mathrm{km}$, and "
        "total time is $1.0+0.5=1.5\\,\\mathrm{h}$. "
        "(b) Average speed = total distance ÷ total time = "
        "$330\\div1.5=220\\,\\mathrm{km/h}$. "
        "(c) Displacement is a vector from start to finish, so the southward leg cancels "
        "part of the northward leg: taking north as positive, displacement "
        "$=240-90=150\\,\\mathrm{km}$ north. "
        "(d) Average velocity uses displacement, not distance: "
        "$v=150\\div1.5=100\\,\\mathrm{km/h}$ north. The direction is essential; without "
        "it, the velocity is not fully stated."
    ),
    "EXAM-MOTION-03-1": (
        "(a) The distance stays at $8\\,\\mathrm{m}$ from $t=0\\,\\mathrm{s}$ to "
        "$t=6\\,\\mathrm{s}$, so the object is at rest during that interval. "
        "(b) For the rising section I use the two endpoints on that section only: "
        "$(t_1,d_1)=(6\\,\\mathrm{s},8\\,\\mathrm{m})$ and "
        "$(t_2,d_2)=(9\\,\\mathrm{s},32\\,\\mathrm{m})$. Speed = change in distance ÷ "
        "change in time = $(32-8)\\div(9-6)=24\\div3=8.0\\,\\mathrm{m/s}$."
    ),
    "EXAM-MOTION-03-2": (
        "(a) In section 1 the distance rises steadily, so the object moves at constant "
        "speed. In section 2 the distance is unchanged, so the object is at rest. In "
        "section 3 the distance rises steadily again at a steeper rate, so the object "
        "moves at a greater constant speed than in section 1. "
        "(b) Section 1: speed = $(24-0)\\div(4-0)=24\\div4=6.0\\,\\mathrm{m/s}$. Section 3, "
        "using only its own endpoints: speed = "
        "$(40-24)\\div(9-7)=16\\div2=8.0\\,\\mathrm{m/s}$. Since $8.0>6.0$, section 3 is "
        "the faster of the two."
    ),
    "EXAM-MOTION-03-3": (
        "(a) The cyclist is at rest from $t=5\\,\\mathrm{s}$ to $t=9\\,\\mathrm{s}$, where "
        "the distance is flat. "
        "(b) Taking two points from the first straight section — for example $(0,0)$ and "
        "$(5,20)$ — the speed is $(20-0)\\div(5-0)=4.0\\,\\mathrm{m/s}$. "
        "(c) For the final section, using its own endpoints: "
        "$(50-20)\\div(15-9)=30\\div6=5.0\\,\\mathrm{m/s}$. The final section is steeper "
        "on the graph and $5.0>4.0$, so the final section is the faster of the two."
    ),
    "EXAM-MOTION-04-1": (
        "(a) Section 1 is horizontal, so the car moves at constant speed. In section 2 "
        "the speed rises steadily, so the car accelerates uniformly (speeding up at a "
        "constant rate). Section 3 is horizontal again at a higher value than section 1, "
        "so the car moves at a greater constant speed than before. "
        "(b) Distance in each section is the area under that part of the graph. "
        "Section 1 is a rectangle: $6\\times5=30\\,\\mathrm{m}$. Section 2 is a trapezium: "
        "$\\tfrac12(6+14)(9-5)=\\tfrac12(20)(4)=40\\,\\mathrm{m}$. Section 3 is a "
        "rectangle: $14\\times(12-9)=14\\times3=42\\,\\mathrm{m}$. "
        "(c) Total distance = $30+40+42=112\\,\\mathrm{m}$."
    ),
    "EXAM-MOTION-04-2": (
        "(a) The area under a speed–time graph represents the distance travelled, not "
        "the acceleration. "
        "(b) The correct unit is the metre, $\\mathrm{m}$. "
        "(c) The height of the graph is a speed, with unit $\\mathrm{m/s}$, and the width "
        "is a time, with unit $\\mathrm{s}$. Multiplying gives "
        "$\\mathrm{m/s}\\times\\mathrm{s}=\\mathrm{m}$, so the area must have units of "
        "metres. A unit of $\\mathrm{m/s^2}$ would arise from speed ÷ time, not "
        "speed × time, so it does not fit this calculation."
    ),
    "EXAM-MOTION-04-3": (
        "(a) The speed at $t=7\\,\\mathrm{s}$ is $12\\,\\mathrm{m/s}$, read directly off "
        "the graph. "
        "(b) Between $t=10\\,\\mathrm{s}$ and $t=14\\,\\mathrm{s}$ the graph falls "
        "steadily from $12\\,\\mathrm{m/s}$ to $0\\,\\mathrm{m/s}$, so the train "
        "decelerates uniformly to rest. "
        "(c) The first $4\\,\\mathrm{s}$ (from $0$ to $4\\,\\mathrm{s}$) is a triangle "
        "with base $4\\,\\mathrm{s}$ and height $12\\,\\mathrm{m/s}$, so the distance is "
        "$\\tfrac12\\times4\\times12=24\\,\\mathrm{m}$. "
        "(d) The flat middle section between $t=4\\,\\mathrm{s}$ and $t=10\\,\\mathrm{s}$ "
        "is a rectangle of area $12\\times6=72\\,\\mathrm{m}$, and the final triangular "
        "deceleration section has area $\\tfrac12\\times4\\times12=24\\,\\mathrm{m}$. The "
        "total distance travelled is therefore $24+72+24=120\\,\\mathrm{m}$."
    ),
    "EXAM-MOTION-05-1": (
        "(a) Change in speed is $\\Delta v=22-4=18\\,\\mathrm{m/s}$, over "
        "$\\Delta t=6\\,\\mathrm{s}$. Acceleration is "
        "$a=\\Delta v\\div\\Delta t=18\\div6=3.0\\,\\mathrm{m/s^2}$. "
        "(b) Check by substitution: in $6\\,\\mathrm{s}$ at $3.0\\,\\mathrm{m/s^2}$ the "
        "speed gains $3.0\\times6=18\\,\\mathrm{m/s}$, so the final speed is "
        "$4+18=22\\,\\mathrm{m/s}$, which matches the given final speed."
    ),
    "EXAM-MOTION-05-2": (
        "(a) Taking forward as positive, $a=(v-u)\\div t=(0-18)\\div9=-2.0\\,\\mathrm{m/s^2}$. "
        "(b) The negative sign means the acceleration is directed backwards — opposite to "
        "the bus's forward motion. "
        "(c) The bus's velocity is positive (forward) while its acceleration is negative "
        "(backward), so their signs are opposite. When velocity and acceleration have "
        "opposite signs, the object is slowing down, which is what is happening to the "
        "bus. By contrast, if a backward-moving object (velocity negative) is given a "
        "further negative acceleration, both signs are the same and the object actually "
        "speeds up in the backward direction — so a negative acceleration does not always "
        "mean slowing down. The rule is that opposite signs mean slowing down, and "
        "same signs mean speeding up."
    ),

    # U02 Mass, Weight and Density ----------------------------------------
    "EXAM-P02-01-1": (
        "(a) Weight $W=mg=4.0\\times9.8=39.2\\,\\mathrm{N}$. "
        "(b) Mass is the amount of matter in the trolley and does not change with "
        "location, so it remains $4.0\\,\\mathrm{kg}$ in the new region. The new weight "
        "uses the local field strength: $W=mg=4.0\\times3.7=14.8\\,\\mathrm{N}$."
    ),
    "EXAM-P02-01-2": (
        "Mass is the amount of matter in the object, and it does not depend on where the "
        "object is located. Weight is the gravitational force exerted on that mass by the "
        "local gravitational field, so it depends on the field strength in the place "
        "where the object sits. Different locations — the Earth's surface, the Moon, open "
        "space — have different gravitational field strengths $g$. Using $W=mg$: since "
        "$m$ is fixed by the object itself but $g$ varies with location, the weight $W$ "
        "changes while the mass does not."
    ),
    "EXAM-P02-02-1": (
        "Place the empty measuring cylinder on the balance and record its mass, "
        "$m_{\\text{empty}}$. Pour the liquid into the cylinder and reweigh the cylinder "
        "with the liquid inside, recording the total mass $m_{\\text{total}}$. The mass "
        "of the liquid alone is the difference, "
        "$m=m_{\\text{total}}-m_{\\text{empty}}$ — subtracting the empty-cylinder mass "
        "removes the glass. Read the volume $V$ of the liquid from the cylinder's scale "
        "at the bottom of the meniscus. The density is then $\\rho=m\\div V$."
    ),
    "EXAM-P02-02-2": (
        "(a) The volume of the solid equals the rise in the water level, since the "
        "displaced water volume equals the solid's volume: "
        "$V=66-42=24\\,\\mathrm{cm^3}$. Density is mass divided by volume: "
        "$\\rho=43.2\\div24=1.8\\,\\mathrm{g/cm^3}$. "
        "(b) Two precautions: the solid must be completely submerged, so that the whole "
        "of its volume displaces water; and there must be no air bubbles trapped against "
        "the solid, because trapped air would add extra displaced volume and give a "
        "too-small density."
    ),
    "EXAM-P02-03-1": (
        "The ball's density ($0.95\\,\\mathrm{g/cm^3}$) is greater than that of liquid A "
        "($0.80\\,\\mathrm{g/cm^3}$), since $0.95>0.80$, so the ball sinks through liquid "
        "A. The ball's density is less than that of liquid B ($1.10\\,\\mathrm{g/cm^3}$), "
        "since $0.95<1.10$, so the ball floats on top of liquid B. Combining the two "
        "results, the ball passes through liquid A and settles at the interface between "
        "the two liquids, resting on the surface of B."
    ),
    "EXAM-P02-03-2": (
        "(a) Density = mass ÷ volume = $212\\div80=2.65\\,\\mathrm{g/cm^3}$. Converting "
        "to SI units, $1\\,\\mathrm{g/cm^3}=1000\\,\\mathrm{kg/m^3}$, so "
        "$\\rho_{\\text{rock}}=2.65\\times1000=2650\\,\\mathrm{kg/m^3}$. "
        "(b) Comparing densities in the same units: "
        "$\\rho_{\\text{rock}}=2650\\,\\mathrm{kg/m^3}$ and "
        "$\\rho_{\\text{water}}=1030\\,\\mathrm{kg/m^3}$. Since $2650>1030$, the rock is "
        "denser than sea water, so the rock sinks."
    ),
}


BUNDLES = [
    "bundles/gcse_ciencias_phys__U01_Measurement_and_Motion.json",
    "bundles/gcse_ciencias_phys__U02_Mass_Weight_and_Density.json",
]


def main():
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    applied = {}
    not_found = set(FULL_SOLUTIONS.keys())
    for b_rel in BUNDLES:
        b_path = os.path.join(ROOT, b_rel)
        # Backup
        bak_path = b_path + f".bak_fs_fix_{stamp}"
        if not os.path.exists(bak_path):
            shutil.copyfile(b_path, bak_path)
        # Load, update, write
        with open(b_path, "rb") as f:
            bundle = json.load(f)
        touched_lessons = 0
        touched_questions = 0
        for lk, lesson in bundle.items():
            if not isinstance(lesson, dict):
                continue
            eqs = lesson.get("exam_questions") or []
            lesson_touched = False
            for q in eqs:
                qid = q.get("id")
                if qid in FULL_SOLUTIONS:
                    # SAFETY: only overwrite if full_solution is missing / trivially empty
                    fs = q.get("full_solution")
                    is_empty = (
                        fs is None
                        or (isinstance(fs, str) and len(fs.strip()) < 20)
                        or (isinstance(fs, list) and not fs)
                    )
                    if not is_empty:
                        print(f"  SKIP {qid}: already has non-trivial full_solution")
                        continue
                    q["full_solution"] = FULL_SOLUTIONS[qid]
                    applied[qid] = len(FULL_SOLUTIONS[qid])
                    not_found.discard(qid)
                    lesson_touched = True
                    touched_questions += 1
            if lesson_touched:
                touched_lessons += 1
        # Write back
        with open(b_path, "wb") as f:
            f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))
        print(f"\n[{b_rel}]  lecciones tocadas: {touched_lessons}  preguntas con FS añadido: {touched_questions}")
        print(f"  Backup: {os.path.basename(bak_path)}")

    print(f"\n=== Resumen ===")
    print(f"  FS aplicados: {len(applied)}")
    for qid, L in sorted(applied.items()):
        print(f"    {qid}: {L} chars")
    if not_found:
        print(f"  NO ENCONTRADOS en los bundles: {sorted(not_found)}")
    else:
        print(f"  Todos los 19 IDs encontrados y aplicados.")


if __name__ == "__main__":
    main()
