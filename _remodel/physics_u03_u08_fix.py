"""Reescribe los 12 full_solution 'trivialmente cortos' de Physics U03 (8) y U08 (4).

Los full_solution actuales son 'Check: ...' de 24-65 chars — útiles como
verificación pero NO son modelo de respuesta completo. Se reemplazan por
respuestas narradas que cubren todos los bullets del mark scheme, preservando
el check final como paso de verificación.

Backup del bundle entero antes de tocar.
Sólo sobrescribe si el full_solution actual es < 80 chars (safety).
"""
import json
import os
import shutil
from datetime import datetime

ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

FULL_SOLUTIONS = {
    # U03 Forces and Pressure ---------------------------------------------
    "EXAM-P03-01-1": (
        "(a) Add the two backward forces together: $5+3=8\\,\\mathrm{N}$ acting backwards. "
        "Subtract this from the forward force to find the resultant: "
        "$14-8=6\\,\\mathrm{N}$. The resultant is $6\\,\\mathrm{N}$ in the forward "
        "direction, because the forward force is larger than the combined backward "
        "forces. "
        "(b) If the two backward forces grew until their total also reached "
        "$14\\,\\mathrm{N}$, the resultant force on the go-kart would be zero, and (by "
        "Newton's first law) the go-kart would travel at constant speed in a straight "
        "line. "
        "Check for (a): $8+6=14$."
    ),
    "EXAM-P03-01-2": (
        "(a) At constant speed, the resultant force is zero, so the air resistance must "
        "balance the thrust exactly: air resistance $=1500\\,\\mathrm{N}$. "
        "(b) With the thrust raised to $1700\\,\\mathrm{N}$ and air resistance unchanged, "
        "the new resultant is $1700-1500=200\\,\\mathrm{N}$ in the forward direction (the "
        "same direction as the thrust). Because there is now a non-zero resultant force "
        "in the direction of motion, the drone's horizontal speed will increase. "
        "Check: $1500+200=1700$."
    ),
    "EXAM-P03-02-1": (
        "Rearranging $F=ma$ gives $a=F/m$. Substituting the values, "
        "$a=4.0\\div0.20=20\\,\\mathrm{m\\,s^{-2}}$. "
        "Check: $0.20\\times20=4.0\\,\\mathrm{N}$."
    ),
    "EXAM-P03-02-2": (
        "(a) Rearranging $F=ma$ gives $m=F/a$. Substituting the values, "
        "$m=750\\div2.5=300\\,\\mathrm{kg}$. "
        "(b) The acceleration always points in the same direction as the resultant "
        "force. If the resultant force acted directly opposite to the object's current "
        "direction of travel, the acceleration would also point in that opposite "
        "direction — that is, backwards — and the object would slow down. "
        "Check for (a): $300\\times2.5=750\\,\\mathrm{N}$."
    ),
    "EXAM-P03-03-1": (
        "(a) Extension = loaded length − unloaded length = $230-200=30\\,\\mathrm{mm}$. "
        "Converting to metres, $30\\,\\mathrm{mm}=0.030\\,\\mathrm{m}$. "
        "(b) The spring constant is $k=F/x=9.0\\div0.030=300\\,\\mathrm{N/m}$. "
        "(c) One valid precaution is to read the length with the eye level with the "
        "scale mark to avoid parallax error — equivalently, use a sight line or a set "
        "square to ensure the measurement is taken perpendicular to the scale. "
        "Check for (b): $300\\times0.030=9.0\\,\\mathrm{N}$."
    ),
    "EXAM-P03-04-1": (
        "(a) Moment = force × perpendicular distance from the pivot "
        "$=9.0\\times0.60=5.4\\,\\mathrm{N\\,m}$. "
        "(b) For the beam to balance, the clockwise and anticlockwise moments about the "
        "pivot must be equal, so the other side's moment must also equal "
        "$5.4\\,\\mathrm{N\\,m}$. Rearranging moment = force × distance to find the "
        "unknown force: $F=5.4\\div0.90=6.0\\,\\mathrm{N}$. "
        "Check for (b): $6.0\\times0.90=5.4\\,\\mathrm{N\\,m}$."
    ),
    "EXAM-P03-04-2": (
        "(a) Moment of the $20\\,\\mathrm{N}$ force "
        "$=20\\times0.15=3.0\\,\\mathrm{N\\,m}$. "
        "(b) For balance, the moment on the second side must also equal "
        "$3.0\\,\\mathrm{N\\,m}$. Rearranging moment = force × distance, "
        "$d=3.0\\div12=0.25\\,\\mathrm{m}$. "
        "Check for (b): $12\\times0.25=3.0\\,\\mathrm{N\\,m}$."
    ),
    "EXAM-P03-06-1": (
        "(a) Pressure = force divided by area: "
        "$p=F\\div A=15\\div0.0000010=1.5\\times10^{7}\\,\\mathrm{Pa}$ (that is, "
        "$15\\,000\\,000\\,\\mathrm{Pa}$). "
        "(b) The sharp point concentrates the applied force onto a very small contact "
        "area, much smaller than that of a flat end of the same overall size. Since "
        "$p=F/A$, for the same applied force a smaller area produces a much larger "
        "pressure. The sharp point therefore delivers enough pressure to push into the "
        "board, which a flat end of the same overall size would not. "
        "Check for (a): $15\\,000\\,000\\times0.0000010=15\\,\\mathrm{N}$."
    ),

    # U08 Nuclear Physics ------------------------------------------------
    "EXAM-P08-01-1": (
        "(a) The lower number is the proton number $Z=3$, so the atom has "
        "$\\mathbf{3}$ protons. The upper number is the mass number $A=7$, and the "
        "neutron number is $A-Z=7-3=\\mathbf{4}$ neutrons. Because the atom is neutral, "
        "the number of electrons equals the number of protons, so there are "
        "$\\mathbf{3}$ electrons. "
        "(b) $^{6}_{3}\\mathrm{Li}$ has the same proton number ($Z=3$) as "
        "$^{7}_{3}\\mathrm{Li}$, which means both are nuclides of the same element "
        "(lithium). Their mass numbers differ ($A=6$ vs $A=7$), which means they have "
        "different numbers of neutrons ($3$ vs $4$). Two nuclides with the same proton "
        "number but different neutron numbers are called isotopes, so "
        "$^{6}_{3}\\mathrm{Li}$ is an isotope of $^{7}_{3}\\mathrm{Li}$. "
        "Check: $3+4=7$ for the first nuclide, and $3+3=6$ for the second."
    ),
    "EXAM-P08-02-1": (
        "(a) Background radiation is the ionising radiation that is always present in "
        "the environment, from a mixture of natural and artificial sources, even when no "
        "particular radioactive source is being used. "
        "(b) Two valid sources include: radon gas escaping from rocks in the ground; "
        "cosmic rays from space; natural radioactive isotopes in food and in the human "
        "body (such as $^{40}\\mathrm{K}$); and medical sources such as X-rays and CT "
        "scans. Any two sources from different categories. "
        "(c) Count rate = total counts ÷ time "
        "$=210\\div70=3\\,\\mathrm{counts/s}$. "
        "Check for (c): $3\\times70=210$."
    ),
    "EXAM-P08-02-2": (
        "(a) First, with the radioactive sample removed (or well shielded), record the "
        "count rate in the same position and over the same length of time — this is the "
        "background count rate. Second, place the sample at the chosen distance from the "
        "detector and record the count rate under the same conditions, giving the "
        "with-sample count rate. "
        "(b) The count rate due to the sample alone is found by subtracting the "
        "background: $23-5=18\\,\\mathrm{counts/s}$. "
        "(c) The distance between the sample and the detector must be the same for both "
        "measurements, because the detected count rate falls with distance and changing "
        "it would alter how background and sample compare. The counting time must also "
        "match, so that the raw counts can be compared directly; otherwise, counts "
        "collected over different times would have to be converted to count rates first, "
        "introducing an extra source of error. "
        "Check for (b): $5+18=23$, matching the with-sample reading."
    ),
    "EXAM-P08-04-1": (
        "(a) The number of half-lives that have passed is $18\\div6=3$. The count rate "
        "halves on each half-life, so starting from $320\\,\\mathrm{counts/min}$: after "
        "1 half-life, $160$; after 2 half-lives, $80$; after 3 half-lives, "
        "$40\\,\\mathrm{counts/min}$. "
        "(b) Individual nuclear decay is random: it is impossible to predict when any "
        "particular nucleus will decay. However, when the sample contains a very large "
        "number of nuclei, the statistical behaviour of the population is highly "
        "predictable, and the half-life describes that average behaviour: in any "
        "6-hour period, on average, half of the remaining nuclei will decay. The two "
        "ideas work together — randomness at the level of individual nuclei, and a "
        "well-defined average across a large population. "
        "Check for (a): $320\\div2^{3}=40$."
    ),
}


BUNDLES = [
    "bundles/gcse_ciencias_phys__U03_Forces_and_Pressure.json",
    "bundles/gcse_ciencias_phys__U08_Nuclear_Physics.json",
]


def main():
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    applied = {}
    skipped_long = []
    not_found = set(FULL_SOLUTIONS.keys())
    for b_rel in BUNDLES:
        b_path = os.path.join(ROOT, b_rel)
        bak_path = b_path + f".bak_fs_rewrite_{stamp}"
        if not os.path.exists(bak_path):
            shutil.copyfile(b_path, bak_path)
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
                if qid not in FULL_SOLUTIONS:
                    continue
                fs = q.get("full_solution")
                # Safety: only overwrite if current FS is empty OR shorter than 80 chars
                # (i.e., only a check-style line).
                is_trivial = (
                    fs is None
                    or (isinstance(fs, str) and len(fs.strip()) < 80)
                    or (isinstance(fs, list) and sum(len(str(x)) for x in fs) < 80)
                )
                if not is_trivial:
                    skipped_long.append((qid, len(str(fs))))
                    continue
                old_len = len(str(fs or ""))
                q["full_solution"] = FULL_SOLUTIONS[qid]
                applied[qid] = (old_len, len(FULL_SOLUTIONS[qid]))
                not_found.discard(qid)
                lesson_touched = True
                touched_questions += 1
            if lesson_touched:
                touched_lessons += 1
        with open(b_path, "wb") as f:
            f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))
        print(f"\n[{b_rel}]  lecciones tocadas: {touched_lessons}  preguntas reescritas: {touched_questions}")
        print(f"  Backup: {os.path.basename(bak_path)}")

    print(f"\n=== Resumen ===")
    print(f"  Reescritos: {len(applied)}")
    for qid, (old, new) in sorted(applied.items()):
        print(f"    {qid}: {old} -> {new} chars")
    if skipped_long:
        print(f"  SALTADOS (ya tenían FS >=80 chars): {skipped_long}")
    if not_found:
        print(f"  NO ENCONTRADOS: {sorted(not_found)}")
    else:
        print(f"  Todos los 12 IDs encontrados y reescritos.")


if __name__ == "__main__":
    main()
