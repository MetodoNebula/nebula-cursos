"""Aplica los 64 arreglos de MCQ descubiertos en la re-auditoría profunda:

- 58 bugs donde `correct` apunta a opción equivocada (fix por heurística:
  último valor de la explicación coincide con UNA opción distinta).
- 6 normalizaciones de `correct` entero (0,1,2,3) a letra (A,B,C,D).

Lee la fix list desde _remodel/mcq_fix_list.json (generada en el paso previo).
Crea backup por bundle con marca temporal. Verifica antes/después.

Safety: para cada arreglo, confirma que el MCQ en el bundle actual tiene el
'correct' antiguo esperado. Si no coincide, lo salta y lo reporta.
"""
import json, os, shutil
from datetime import datetime

ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")


def main():
    fix_list_path = os.path.join(ROOT, "_remodel/mcq_fix_list.json")
    with open(fix_list_path) as f:
        by_bundle = json.load(f)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    applied = []
    skipped = []
    total_expected = sum(len(v) for v in by_bundle.values())
    print(f"Arreglos a aplicar: {total_expected}\n")

    for bundle_rel, fixes in sorted(by_bundle.items()):
        b_path = os.path.join(ROOT, bundle_rel)
        bak = b_path + f".bak_mcq_fix_{stamp}"
        if not os.path.exists(bak):
            shutil.copyfile(b_path, bak)
        bundle = json.load(open(b_path))
        # Build lookup: qid -> (lesson_key, mcq_index)
        for lk, lesson in bundle.items():
            if not isinstance(lesson, dict):
                continue
            for mi, m in enumerate(lesson.get("mcq") or []):
                qid = m.get("id")
                for (fqid, old, new, reason) in fixes:
                    if qid != fqid:
                        continue
                    current = m.get("correct")
                    # Safety: must match expected old value
                    if current != old:
                        skipped.append((bundle_rel, qid, f"current={current!r} expected={old!r}"))
                        continue
                    m["correct"] = new
                    applied.append((bundle_rel, qid, old, new, reason))
        # Write back
        with open(b_path, "wb") as f:
            f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))

    print(f"=== Aplicados: {len(applied)} ===")
    for bundle_rel, qid, old, new, reason in applied:
        print(f"  [{os.path.basename(bundle_rel)[:40]:40s}] {qid}: {old!r} -> {new!r}  ({reason})")

    if skipped:
        print(f"\n=== Saltados: {len(skipped)} ===")
        for b, qid, msg in skipped:
            print(f"  [{os.path.basename(b)}] {qid}: {msg}")

    # Verification round
    print(f"\n=== Verificación post-fix ===")
    for bundle_rel in sorted(by_bundle.keys()):
        bundle = json.load(open(os.path.join(ROOT, bundle_rel)))
        n_mcq = 0
        correct_values = {}
        for lk, lesson in bundle.items():
            if not isinstance(lesson, dict): continue
            for m in lesson.get("mcq") or []:
                n_mcq += 1
                c = m.get("correct")
                correct_values[str(c)] = correct_values.get(str(c), 0) + 1
        print(f"  [{os.path.basename(bundle_rel)[:40]:40s}] {n_mcq} MCQ  correct dist: {correct_values}")


if __name__ == "__main__":
    main()
