"""Chemistry U08 (10) + U09 (10) = 20 full_solution narrados."""
import json, os, shutil
from datetime import datetime

ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

FS = {
    # U08 Periodic Table
    "EXAM-C08-01-1": (
        "Elements in the same group of the periodic table tend to react in similar "
        "ways because they all have the same number of outer-shell electrons, and it "
        "is the outer-shell electrons that take part in chemical reactions. Every "
        "element in Group I, for example, has one electron in its outer shell, so "
        "they all tend to lose that one electron and form a $+1$ ion when they "
        "react — their chemistry is essentially the same. Elements in the same "
        "period, by contrast, share only the same number of occupied shells, not "
        "the same number of outer-shell electrons. As you move across a period, the "
        "outer-shell electron count goes up by one at each step, so the chemistry "
        "changes dramatically — from reactive metals that lose electrons on the "
        "left, to reactive non-metals that gain them on the right, and finally to "
        "inert noble gases. Because the outer-electron count is what drives "
        "chemistry, periods do not share chemical behaviour but groups do."
    ),
    "EXAM-C08-01-2": (
        "(a) The student's claim is not fully supported by the data. Melting point "
        "rises from magnesium to calcium (650 → 842 °C), but then falls from "
        "calcium to strontium (842 → 777 °C), so the trend is not 'always increases'. "
        "(b) A better description is that the melting point does not change in one "
        "consistent direction — it rises at first and then falls, rather than "
        "steadily increasing. "
        "(c) A general trend can still be scientifically useful even with exceptions "
        "because it allows us to make cautious predictions for an element we do not "
        "yet have data for (we can at least guess what region it should land in). "
        "A second use is that an element which breaks the pattern stands out as "
        "scientifically interesting: it is a signal to look more closely at it, "
        "because it may teach us something new about the chemistry behind the trend."
    ),
    "EXAM-C08-02-1": (
        "(a) The melting point decreases down Group I: from lithium to sodium it "
        "drops from 181 °C to 98 °C, and then from sodium to potassium it drops "
        "further to 63 °C — a consistent decrease at both of the given steps. "
        "(b) The step size is shrinking as we go down: the first step was 83 °C "
        "(lithium to sodium) and the second was only 35 °C (sodium to potassium). "
        "The next step (potassium to rubidium) is likely to be smaller still, but "
        "in the same downward direction, so rubidium's melting point should sit a "
        "little below 63 °C — perhaps somewhere in the range of about 35–50 °C. "
        "An exact value cannot be pinned down from just three data points, but "
        "the trend justifies a prediction somewhere in this region, lower than "
        "potassium's value."
    ),
    "EXAM-C08-02-2": (
        "(a) The statement is not consistent with every pair in the data. The "
        "density rises from lithium (0.53) to sodium (0.97), but then falls "
        "slightly from sodium to potassium (0.86), so density does not increase at "
        "every step. "
        "(b) The statement can still be a correct description of the overall trend "
        "because across the whole group density is rising on average — rubidium "
        "and caesium, further down, are much denser than lithium. A one-step dip "
        "in the middle of the group does not overturn the general direction when "
        "the pattern is looked at across more elements. "
        "(c) When using this trend to predict rubidium's density, a scientist "
        "should be more cautious than when using the melting-point trend, because "
        "the density data has an inconsistent step (sodium to potassium falls), so "
        "the prediction should be given as a wider range rather than a single "
        "confident value. The melting-point trend, by contrast, fell consistently "
        "in the same direction with just shrinking step sizes, which supports a "
        "tighter prediction. Trends with different levels of consistency deserve "
        "different levels of confidence when they are used."
    ),
    "EXAM-C08-02-3": (
        "(a) The two products are sodium hydroxide and hydrogen. "
        "(b) The word equation is: sodium + water → sodium hydroxide + hydrogen. "
        "(c) The balanced symbol equation with state symbols is "
        "$2\\mathrm{Na(s)} + 2\\mathrm{H_2O(l)} \\rightarrow 2\\mathrm{NaOH(aq)} + \\mathrm{H_2(g)}$. "
        "(d) To test for hydrogen, collect a sample of the gas given off in an "
        "inverted test tube and bring a lighted splint to the mouth of the tube. "
        "If the gas is hydrogen, it burns with a characteristic squeaky 'pop'. "
        "(e) A purple colour on universal indicator means the solution is strongly "
        "alkaline, with a pH well above 7 — consistent with the sodium hydroxide "
        "that has been produced in the reaction."
    ),
    "EXAM-C08-03-1": (
        "(a) The colourless solution turns orange-brown as the reaction takes "
        "place. "
        "(b) The word equation is: chlorine + potassium bromide → potassium "
        "chloride + bromine. "
        "(c) The reaction happens because chlorine is more reactive than bromine. "
        "A more reactive halogen displaces a less reactive one from a solution of "
        "its salt — chlorine takes bromine's place paired with potassium, and the "
        "bromine that is freed is what gives the orange-brown colour to the "
        "solution."
    ),
    "EXAM-C08-03-2": (
        "(a) No reaction was expected, because iodine is less reactive than "
        "chlorine. Displacement works in only one direction: a more reactive "
        "halogen can displace a less reactive one, so iodine cannot displace "
        "chlorine from a chloride. "
        "(b) The student's conclusion goes too far. A result in one direction has "
        "been generalised to 'they don't react at all', but the reverse direction "
        "actually does work — chlorine (more reactive) added to a solution of "
        "iodide would push the less reactive iodine out. So it is not that the "
        "halogens never react with each other; it is that this particular "
        "direction cannot react. "
        "(c) If chlorine were bubbled through potassium iodide solution, the "
        "colourless liquid would turn orange-brown as iodine is displaced from "
        "the iodide. In words: chlorine + potassium iodide → potassium chloride "
        "+ iodine."
    ),
    "EXAM-C08-03-3": (
        "(a) The word equation is: chlorine + potassium iodide → potassium "
        "chloride + iodine. "
        "(b) With formulae and state symbols: "
        "$\\mathrm{Cl_2(g)} + 2\\mathrm{KI(aq)} \\rightarrow 2\\mathrm{KCl(aq)} + \\mathrm{I_2(aq)}$. "
        "Two formula units of KI are needed so that the two chlorines each find a "
        "partner. "
        "(c) Removing the spectator potassium ions, which appear unchanged on both "
        "sides, leaves the ionic equation: "
        "$\\mathrm{Cl_2(aq)} + 2\\mathrm{I^-(aq)} \\rightarrow 2\\mathrm{Cl^-(aq)} + \\mathrm{I_2(aq)}$. "
        "The equation is balanced for both atoms and charge (zero on each side). "
        "(d) The colourless solution turns brown as the reaction takes place. The "
        "substance responsible for the colour is iodine, $\\mathrm{I_2}$, "
        "displaced from the potassium iodide by the more reactive chlorine."
    ),
    "EXAM-C08-04-1": (
        "Iron and sodium sit in very different parts of the periodic table — iron "
        "is a transition element and sodium is a Group I metal — and the two "
        "families have very different typical properties, so describing iron as "
        "'a typical reactive, soft, low-density metal like sodium' is misleading. "
        "Looking at specific data: iron has a much higher melting point (about "
        "1538 °C) than sodium (98 °C), and iron is much denser (about 7.87 g/cm³) "
        "than sodium (0.97 g/cm³), so neither 'low-density' nor 'soft' describes "
        "iron in any meaningful way. Iron also does not react vigorously with "
        "cold water, whereas sodium reacts immediately and violently. The words "
        "'soft, reactive and low-density' describe the Group I metals "
        "specifically; they should not be used as if they described metals in "
        "general, and iron is a clear counter-example of how different transition "
        "metals are from Group I metals."
    ),
    "EXAM-C08-04-2": (
        "(a) Noble gases exist as single atoms because their outer shells are "
        "already full, so there is no driving force for them to bond with anything "
        "— including with each other. Bonding happens when atoms can reach a more "
        "stable, full-shell configuration by sharing, gaining or losing electrons, "
        "but a noble gas atom already has a full outer shell on its own and so has "
        "no reason to form any bond. "
        "(b) Argon's electron configuration is 2,8,8 — the outer shell, as far as "
        "argon uses it, holds eight electrons, which is the full octet. With a "
        "full outer shell, argon has no tendency to gain, lose or share any "
        "electrons, so it does not take part in chemical reactions — which is "
        "what 'inert' means. "
        "(c) In welding the metal is heated to very high temperatures, and at "
        "those temperatures it would react readily with oxygen from the air to "
        "form a weakened oxide. Flushing the area around the weld with a noble "
        "gas replaces the air with something that does not react with the hot "
        "metal, so no oxide forms and the joint stays clean and strong."
    ),

    # U09 Metals
    "EXAM-C09-01-1": (
        "Copper has a higher electrical conductivity than aluminium, which is "
        "the most important property for short-distance wiring where every bit of "
        "resistance counts and the length is small enough that weight is not a "
        "limiting factor. Inside a building, the cable runs are not very long, so "
        "copper's slightly higher cost per metre is easily paid back by its "
        "better conduction. Aluminium has a lower density than copper — roughly "
        "a third of it — which makes it much lighter per metre of cable. For long "
        "overhead cables strung between pylons, the cable has to support its own "
        "weight across hundreds of metres, so a lower density means the pylons "
        "can be further apart and the whole system is cheaper and more practical. "
        "Aluminium's slightly lower conductivity is tolerable here because the "
        "cable can be made thicker to compensate, and the weight saving still "
        "wins."
    ),
    "EXAM-C09-01-2": (
        "The order of reactivity, from most reactive to least reactive, is X, "
        "then Y, then Z. X is the most reactive because it reacts with cold "
        "water, bubbling vigorously — only fairly reactive metals do that. Y is "
        "intermediate: it does not react with cold water at all, but it does "
        "react with dilute acid, which is a more aggressive test. Z is the least "
        "reactive of the three because it shows no reaction with either cold "
        "water or dilute acid, so neither test can get it to give up electrons. "
        "In both cases where bubbles appeared (X in water and Y in acid), the gas "
        "being released is hydrogen — the metal takes the place of hydrogen in "
        "the water or acid and the hydrogen is pushed out."
    ),
    "EXAM-C09-02-1": (
        "The claim is incorrect: brass is not a compound. Brass is a mixture — an "
        "alloy of copper and zinc. The copper-to-zinc ratio in brass can be varied "
        "by the manufacturer (typical brasses range from roughly 60:40 to 90:10 "
        "copper:zinc), and different ratios give slightly different properties, "
        "so there is no single fixed composition the way there is in a true "
        "compound (water is always exactly $\\mathrm{H_2O}$). The fact that brass "
        "has one familiar name does not imply a fixed composition; many mixtures "
        "— steel, air, bronze — share a single common name while having variable "
        "makeup. A name is just a label people recognise, not evidence of a "
        "chemical formula."
    ),
    "EXAM-C09-02-2": (
        "In a pure metal, all the atoms are the same size, so they stack into "
        "regular layers that can easily slide past one another when a force is "
        "applied. That sliding is what makes a pure metal malleable and bendable, "
        "but it also means the pure metal is not especially hard. When a "
        "different-sized element is alloyed in, its atoms sit in the lattice and "
        "distort the regular layers around them — the layers no longer line up "
        "smoothly from one region to the next. When a force now tries to slide "
        "one layer past the next, it meets resistance at every distortion, so "
        "sliding is blocked or at least hindered. This hindered sliding is what "
        "makes the alloy harder and stronger than the pure metal. For the same "
        "reason, the alloy is less malleable than the pure metal — malleability "
        "depends on layers being able to slide, and that is exactly what the "
        "distortions reduce. Harder means worse at bending, not just stronger."
    ),
    "EXAM-C09-03-1": (
        "Based on the student's evidence, tin is more reactive than lead. The "
        "first test — lead placed in tin(II) chloride solution — showed no "
        "reaction, which tells us lead is not reactive enough to push tin out of "
        "its salt (lead cannot displace tin). The second test — tin placed in "
        "lead(II) nitrate solution — produced a visible grey solid on the tin "
        "strip, which is a clear reaction, so tin is reactive enough to displace "
        "lead from its salt. The two observations are consistent with each other, "
        "not contradictory: both agree that tin sits above lead in the reactivity "
        "series, because a more reactive metal displaces a less reactive one from "
        "a solution of its salt, and never the other way round. The grey solid "
        "formed on the tin strip is lead metal, displaced from the solution by "
        "the tin."
    ),
    "EXAM-C09-03-2": (
        "Zinc is more reactive than copper, which in electron terms means zinc "
        "loses its outer electrons more readily than copper does. When a piece "
        "of zinc is placed in copper sulfate solution, the zinc atoms give up "
        "two electrons each to become $\\mathrm{Zn^{2+}}$ ions "
        "($\\mathrm{Zn \\rightarrow Zn^{2+} + 2e^-}$), and the copper(II) ions "
        "already in the solution pick up those electrons and are discharged as "
        "copper metal ($\\mathrm{Cu^{2+} + 2e^- \\rightarrow Cu}$). The reverse "
        "does not work: copper does not displace zinc from zinc sulfate because "
        "copper does not lose its electrons as readily as zinc does, so it cannot "
        "trade electrons for the $\\mathrm{Zn^{2+}}$ ions in the solution. "
        "Electron transfer always runs from the more reactive metal (easier to "
        "oxidise) to the less reactive one, so the copper simply stays where it "
        "is and the solution is unchanged."
    ),
    "EXAM-C09-04-1": (
        "Rusting of iron needs both oxygen and water to be present at the same "
        "time — neither one on its own is enough to make iron rust. In the sealed "
        "jar of dry oxygen gas, the iron is surrounded by plenty of oxygen but "
        "there is no water for oxygen to react with the iron through, so the "
        "nail does not rust. In the boiled water sealed under a layer of oil, "
        "the water is there in plenty, but boiling drove the dissolved oxygen "
        "out of the water and the oil layer above stops any new oxygen reaching "
        "it, so the nail is in contact with water that contains no oxygen — and "
        "again, no rusting. The two set-ups are opposite sides of the same rule: "
        "remove either oxygen or water from the iron's surroundings, and rusting "
        "cannot happen."
    ),
    "EXAM-C09-04-2": (
        "Paint protects the hull by acting as a physical barrier: it stops "
        "seawater and oxygen from reaching the iron underneath, so the rusting "
        "reaction simply cannot start where the paint is intact. The zinc blocks "
        "work differently: they provide sacrificial protection. Zinc is more "
        "reactive than iron, so when the hull and the zinc are both immersed in "
        "seawater and electrically connected (bolted to the same metal body), "
        "zinc loses electrons more readily than iron does. The zinc corrodes "
        "(is oxidised) in preference to the iron — the zinc is sacrificed to "
        "save the hull. Because the seawater acts as a conductor, this "
        "protection reaches through the water to spots some distance from any "
        "particular block. At a point where the paint has been scratched but no "
        "zinc block is nearby, the physical barrier is gone and the sacrificial "
        "protection is too weak at that distance to fully reach the spot — so "
        "the iron there is left exposed to seawater and oxygen, and it rusts. "
        "The zinc blocks need to be close enough to the hull for the "
        "seawater/electrical path to still carry useful protection."
    ),
    "EXAM-C09-05-1": (
        "Carbon can be used to extract iron because iron is less reactive than "
        "carbon. In the reactivity series, carbon sits above iron, so carbon "
        "(usually in the form of carbon monoxide, CO) can take the oxygen from "
        "iron(III) oxide and release the iron metal. Aluminium, by contrast, is "
        "more reactive than carbon — aluminium sits above carbon in the "
        "reactivity series — so carbon cannot pull the oxygen off aluminium "
        "oxide. Aluminium holds its oxygen more tightly than carbon can offer, "
        "and simply heating the mixture hotter does not fix this, because the "
        "bonding strengths are set by the chemistry, not by temperature alone. "
        "Instead, aluminium is extracted by electrolysis of molten aluminium "
        "oxide (dissolved in cryolite to lower the melting point). Electrolysis "
        "uses electricity to force the reduction, which chemistry on its own "
        "cannot do."
    ),
    "EXAM-C09-05-2": (
        "(a) The hot air blown in burns the coke to form carbon dioxide: "
        "$\\mathrm{C + O_2 \\rightarrow CO_2}$. That hot carbon dioxide then "
        "passes further up through more hot coke and is reduced back to carbon "
        "monoxide: $\\mathrm{CO_2 + C \\rightarrow 2CO}$. The carbon monoxide is "
        "the real reducing agent, and it attacks the hematite (iron(III) oxide) "
        "higher up the furnace: "
        "$\\mathrm{Fe_2O_3 + 3CO \\rightarrow 2Fe + 3CO_2}$. The iron is "
        "produced as a molten metal that trickles down and is tapped from the "
        "bottom of the furnace. "
        "(b) The limestone (calcium carbonate) is decomposed by the heat: "
        "$\\mathrm{CaCO_3 \\rightarrow CaO + CO_2}$. The calcium oxide that "
        "forms then reacts with the silicon dioxide (sand and other acidic "
        "impurities) in the ore: "
        "$\\mathrm{CaO + SiO_2 \\rightarrow CaSiO_3}$. The product, calcium "
        "silicate, is molten slag that is less dense than the molten iron, so "
        "it floats above it and is tapped off separately from a higher outlet, "
        "keeping it apart from the molten iron that is tapped from the bottom."
    ),
}


BUNDLES = [
    "bundles/gcse_ciencias_chem__U08_The_Periodic_Table.json",
    "bundles/gcse_ciencias_chem__U09_Metals.json",
]


def main():
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    applied = {}
    not_found = set(FS.keys())
    for b_rel in BUNDLES:
        b_path = os.path.join(ROOT, b_rel)
        bak = b_path + f".bak_fs_narrate_{stamp}"
        if not os.path.exists(bak):
            shutil.copyfile(b_path, bak)
        bundle = json.load(open(b_path))
        for lk, lesson in bundle.items():
            if not isinstance(lesson, dict):
                continue
            for q in lesson.get("exam_questions") or []:
                qid = q.get("id")
                if qid not in FS: continue
                fs = q.get("full_solution")
                is_empty = (fs is None
                            or (isinstance(fs, str) and len(fs.strip()) < 20)
                            or (isinstance(fs, list) and sum(len(str(x)) for x in fs) < 20))
                if not is_empty:
                    print(f"  SKIP {qid}")
                    continue
                q["full_solution"] = FS[qid]
                applied[qid] = len(FS[qid])
                not_found.discard(qid)
        with open(b_path, "wb") as f:
            f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))
        print(f"[{b_rel}] bak: {os.path.basename(bak)}")

    print(f"\n=== Resumen ===")
    print(f"  FS aplicados: {len(applied)}")
    for qid, L in sorted(applied.items()):
        print(f"    {qid}: {L} chars")
    if not_found:
        print(f"  NO ENCONTRADOS: {sorted(not_found)}")


if __name__ == "__main__":
    main()
