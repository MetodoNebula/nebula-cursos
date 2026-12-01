"""Chemistry U10 (8) + U11 (14) = 22 full_solution narrados. Cierre de Chemistry."""
import json, os, shutil
from datetime import datetime

ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

FS = {
    # U10 Environmental Chemistry
    "EXAM-C10-01-1": (
        "(a) To test whether the liquid contains water at all, add a small amount of "
        "anhydrous copper(II) sulfate — a white powder. If water is present the powder "
        "turns blue on contact; if there is no water the powder stays white. "
        "(Anhydrous cobalt(II) chloride gives the same style of test with a blue-to-pink "
        "colour change.) "
        "(b) To test whether the water is pure, measure its boiling point. Pure water "
        "boils at exactly 100 °C at normal atmospheric pressure, and it does so at a "
        "single sharp temperature. If the liquid boils at exactly 100 °C, that "
        "supports a 'yes' answer. If it boils instead at a shifted temperature, or "
        "over a range of temperatures rather than at a single value, then impurities "
        "are present and it is not pure water. (Freezing point works the same way: "
        "pure water freezes sharply at 0 °C.)"
    ),
    "EXAM-C10-01-2": (
        "Sedimentation lets coarse insoluble solids (sand, large particles) sink to "
        "the bottom of a settling tank under gravity, so most of the heavy material is "
        "removed before anything more delicate is attempted. Filtration then passes "
        "the water through a fine filter to remove the smaller suspended solids that "
        "did not settle out — the water comes out clear. Carbon treatment passes the "
        "clear water over activated carbon, which absorbs dissolved substances that "
        "cause unpleasant tastes or odours. Chlorination adds a small, carefully "
        "controlled amount of chlorine to disinfect the water by killing any "
        "microorganisms still present. Disinfection is done last, not first, because "
        "any solids left in the water would physically shield microorganisms from the "
        "chlorine, so some would survive; the solids would also react with the "
        "chlorine themselves, wasting it. Removing the solids first means the chlorine "
        "gets to work on a clean target population of microorganisms and is not used "
        "up by anything else."
    ),
    "EXAM-C10-02-1": (
        "The balanced equation for complete combustion of propane is "
        "$\\mathrm{C_3H_8 + 5O_2 \\rightarrow 3CO_2 + 4H_2O}$. With a plentiful oxygen "
        "supply, each carbon ends up with enough oxygen to become $\\mathrm{CO_2}$ and "
        "each hydrogen ends up as part of $\\mathrm{H_2O}$. If propane is burned with "
        "too little oxygen, there is not enough to make a full $\\mathrm{CO_2}$ for "
        "every carbon, and incomplete combustion takes place. In that case carbon "
        "monoxide (CO) forms where a carbon only picked up one oxygen instead of two, "
        "and under even more limited oxygen, carbon particulates (soot) are also "
        "released where a carbon picked up no oxygen at all."
    ),
    "EXAM-C10-02-2": (
        "Clean, dry air has an approximate composition of about 78% nitrogen, about "
        "21% oxygen, and about 1% other gases — mainly argon with a small amount of "
        "carbon dioxide and trace amounts of other gases. A sample taken from a busy "
        "city street may show a slightly different composition, for example a bit "
        "more carbon dioxide and some pollutant gases (CO, $\\mathrm{NO_x}$, "
        "particulates) from traffic. The reference value is not wrong, because air "
        "is a mixture, not a compound: the proportions of a mixture are not fixed, so "
        "local samples can drift slightly around the standard composition depending "
        "on human activity, humidity and biology. The reference value just describes "
        "a typical clean, dry atmosphere."
    ),
    "EXAM-C10-03-1": (
        "Sulfur dioxide: a typical source is the burning of fossil fuels (especially "
        "coal) that contain sulfur impurities. A specific harm is that in the "
        "atmosphere $\\mathrm{SO_2}$ dissolves in rain and is oxidised to form acid "
        "rain (sulfuric acid), which damages buildings made of limestone or marble "
        "and harms plant and aquatic life. A source-targeting mitigation is to use "
        "low-sulfur fuel or remove sulfur from the fuel before burning, so there is "
        "less sulfur available to react in the first place. "
        "Carbon monoxide: the source is the incomplete combustion of carbon-containing "
        "fuels when oxygen is limited. A specific harm is that CO is toxic — it binds "
        "to haemoglobin in the blood more strongly than oxygen does, which reduces "
        "the blood's capacity to carry oxygen to the body. A source-targeting "
        "mitigation is to make sure the combustion has enough oxygen (well-tuned "
        "engines, well-ventilated heaters), so complete combustion to $\\mathrm{CO_2}$ "
        "takes place and CO is not formed to begin with."
    ),
    "EXAM-C10-03-2": (
        "The Earth's warm surface continuously emits thermal radiation outward into "
        "the atmosphere, mostly as infrared. Carbon dioxide molecules in the "
        "atmosphere absorb some of this outgoing infrared — the frequencies of "
        "infrared absorbed match natural vibrations of the $\\mathrm{CO_2}$ molecule, "
        "so the energy is taken into the molecule rather than passing freely through. "
        "The excited $\\mathrm{CO_2}$ molecules then re-emit infrared radiation in "
        "all directions, and because some of that re-emitted radiation goes back "
        "downward toward the Earth's surface, less of the surface's original outgoing "
        "thermal radiation escapes to space. With less thermal energy leaving, the "
        "surface slowly warms up until a new energy balance is reached. The key point "
        "is that the process is absorption-then-re-emission, not simple reflection — "
        "the radiation is taken in and later released in all directions, which gives "
        "it the chance to be sent downward as well as upward."
    ),
    "EXAM-C10-04-1": (
        "One method is to use low-sulfur fuel (or remove sulfur from the fuel before "
        "burning). Less sulfur in the fuel means less sulfur available to be oxidised "
        "when the fuel burns, so less $\\mathrm{SO_2}$ is produced in the first "
        "place. A second, distinct method is flue-gas desulfurisation, where the "
        "exhaust gases are passed through calcium oxide (lime) or calcium carbonate "
        "before being released. The $\\mathrm{SO_2}$ reacts with the solid base: "
        "$\\mathrm{CaO + SO_2 \\rightarrow CaSO_3}$. The solid product, calcium "
        "sulfite, can then be removed from the flue gas (collected in filters), so "
        "the $\\mathrm{SO_2}$ that did form is taken out of the stream before it "
        "reaches the atmosphere, rather than being released."
    ),
    "EXAM-C10-04-2": (
        "Nitrogen oxides form inside a car engine because the combustion chamber "
        "contains both nitrogen gas and oxygen gas (both from the air that was sucked "
        "in), and the very high temperatures of combustion give these two normally "
        "unreactive gases enough energy to react with each other. A catalytic "
        "converter deals with the pollutants afterwards by making them react "
        "together: $\\mathrm{2CO + 2NO \\rightarrow 2CO_2 + N_2}$. Carbon monoxide "
        "is oxidised to carbon dioxide and nitrogen monoxide is reduced to harmless "
        "nitrogen gas, all catalysed on a hot platinum/rhodium surface inside the "
        "converter. One pollutant that remains in the exhaust after the converter "
        "has acted is carbon dioxide — the converter does not remove $\\mathrm{CO_2}$ "
        "and actually adds a little extra by converting CO into it. So a catalytic "
        "converter addresses local air pollution (CO, NO) but not the greenhouse-gas "
        "problem."
    ),

    # U11 Organic Chemistry
    "EXAM-C11-01-1": (
        "(a) The displayed formula of ethene shows two carbon atoms joined by a "
        "double bond (C=C), with each carbon also bonded to two hydrogen atoms. Each "
        "line between atoms represents one shared pair of electrons, so the double "
        "bond is drawn as two parallel lines between the two carbons. "
        "(b) The molecular formula is $\\mathrm{C_2H_4}$. "
        "(c) Ethene is described as unsaturated because it contains a C=C double "
        "bond: the two carbons are using one extra bond between them, and that "
        "extra bond can be opened up to let further atoms add across it. Ethane, "
        "by contrast, has only single C–C and C–H bonds — every bond is already "
        "being used to its maximum, so no more atoms can add without first breaking "
        "an existing bond. That is what 'saturated' means."
    ),
    "EXAM-C11-01-2": (
        "(a) But-1-ene has four carbons in a chain with the C=C double bond between "
        "carbons 1 and 2 (at the end): $\\mathrm{CH_2=CH-CH_2-CH_3}$. But-2-ene has "
        "the same four carbons but with the double bond between carbons 2 and 3 "
        "(in the middle): $\\mathrm{CH_3-CH=CH-CH_3}$. "
        "(b) Two different compounds can share the same molecular formula because "
        "the molecular formula only counts how many of each type of atom there are, "
        "not how they are joined up. Different positions of the double bond give "
        "different arrangements, and different arrangements are different compounds "
        "with different properties — this is an example of isomerism. "
        "(c) In but-1-ene, carbon 4 is the only carbon with three hydrogens — it is "
        "the $-\\mathrm{CH_3}$ group at the end away from the double bond. In "
        "but-2-ene, the double bond sits in the middle of the chain, which leaves "
        "both ends of the molecule as $-\\mathrm{CH_3}$ groups, so carbons 1 and 4 "
        "each carry three hydrogens — two $-\\mathrm{CH_3}$ ends, instead of just one."
    ),
    "EXAM-C11-02-1": (
        "(a) Crude oil is a mixture — specifically a mixture of many different "
        "hydrocarbons with a wide range of chain lengths. "
        "(b) The physical property that fractional distillation uses to separate the "
        "mixture into fractions is boiling point. Different hydrocarbons boil at "
        "different temperatures, and the column exploits this. "
        "(c) One named fraction is petrol (gasoline), used as fuel in car engines. "
        "(Other acceptable combinations: diesel for lorries and buses; kerosene for "
        "aircraft; bitumen for road surfaces; refinery gas for domestic heating. "
        "Any correct named fraction with its correct matching use is valid.)"
    ),
    "EXAM-C11-02-2": (
        "Bitumen has very long hydrocarbon chains. Long chains have a lot of surface "
        "along which neighbouring molecules can attract each other, so the "
        "intermolecular forces between bitumen molecules are strong — a lot of "
        "energy is needed to pull the molecules apart into a gas. This gives bitumen "
        "a very high boiling point, so it is the first fraction to condense from "
        "the hot vapour, near the hot bottom of the fractionating column where "
        "temperatures are still high enough for most other hydrocarbons to stay as "
        "vapour. Refinery gas, by contrast, consists of very short hydrocarbon "
        "chains (one to four carbons). Short chains have very little surface for "
        "intermolecular attraction, so these forces are weak, little energy is "
        "needed to separate the molecules, and the boiling point is very low. Only "
        "at the cool top of the column, where temperatures are low enough, do "
        "refinery gases finally condense (many stay gaseous and are collected as "
        "gas). In summary: a longer chain means stronger intermolecular attraction, "
        "which means a higher boiling point, which means the fraction condenses "
        "lower in the hotter part of the column."
    ),
    "EXAM-C11-03-1": (
        "(a) A saturated hydrocarbon is one that contains only single covalent bonds "
        "between carbons — no C=C double bonds and no $\\mathrm{C}\\equiv\\mathrm{C}$ "
        "triple bonds. Every carbon atom is bonded to as many other atoms as it can "
        "be, so no more atoms can add without first breaking an existing bond. "
        "(b) The two products of complete combustion of any hydrocarbon fuel are "
        "carbon dioxide and water."
    ),
    "EXAM-C11-03-2": (
        "Alkanes are generally unreactive because they contain only strong single "
        "covalent bonds (C–C and C–H), and these bonds take a lot of energy to "
        "break. Under most everyday conditions there is simply not enough energy "
        "available to break them, so an alkane just sits there without reacting. "
        "Combustion, however, happens because starting the reaction (a spark or a "
        "flame) supplies enough energy to break some of those bonds and get it "
        "going; once it is going, the heat released by the reaction then keeps it "
        "supplied with enough energy to continue. The balanced equation for the "
        "complete combustion of propane is "
        "$\\mathrm{C_3H_8 + 5O_2 \\rightarrow 3CO_2 + 4H_2O}$."
    ),
    "EXAM-C11-04-1": (
        "(a) The test for a C=C double bond is to add bromine water (orange) to "
        "the sample. If a double bond is present, the bromine adds across it and "
        "the orange colour disappears — the solution turns colourless. If there "
        "is no double bond, the bromine cannot react and the solution stays "
        "orange. "
        "(b) The catalyst used when hydrogen is added to an alkene is nickel, and "
        "the type of compound formed is an alkane — the C=C double bond is opened "
        "and a hydrogen atom is added to each of the two carbons, giving the "
        "corresponding saturated hydrocarbon."
    ),
    "EXAM-C11-04-2": (
        "With bromine, no catalyst is needed: bromine ($\\mathrm{Br_2}$) adds "
        "spontaneously across the C=C double bond in propene at room temperature, "
        "giving a dibromo-compound (specifically 1,2-dibromopropane, "
        "$\\mathrm{CH_3-CHBr-CH_2Br}$). "
        "With hydrogen, a nickel catalyst is needed to lower the activation energy "
        "enough for the reaction to proceed. Hydrogen adds across the double bond "
        "and the product is the corresponding alkane — in this case propane, "
        "$\\mathrm{C_3H_8}$. "
        "With steam, an acid catalyst (concentrated phosphoric or sulfuric acid) "
        "is needed, and water adds across the double bond. The product is the "
        "corresponding alcohol — here propanol. "
        "The three sets must stay matched: bromine with no catalyst giving a "
        "dibromo-compound; hydrogen with nickel giving the alkane; steam with "
        "acid catalyst giving the alcohol. The reagent, catalyst and product for "
        "each reaction must not be crossed with those from another."
    ),
    "EXAM-C11-05-1": (
        "(a) Ethanol is not classified as a hydrocarbon because it contains oxygen "
        "in addition to carbon and hydrogen — its formula is $\\mathrm{C_2H_5OH}$, "
        "with an $-\\mathrm{OH}$ group. By definition, a hydrocarbon contains only "
        "carbon and hydrogen atoms, so any molecule that also contains another "
        "element (such as the oxygen in ethanol's $-\\mathrm{OH}$ group) is "
        "excluded. "
        "(b) One non-fuel use of ethanol is as a solvent — for example in perfumes "
        "and cosmetics, where it dissolves the fragrance compounds, or in hand "
        "sanitiser and medical wipes, where it dissolves the active ingredients and "
        "kills bacteria."
    ),
    "EXAM-C11-05-2": (
        "The balanced equation for the complete combustion of ethanol is "
        "$\\mathrm{C_2H_5OH + 3O_2 \\rightarrow 2CO_2 + 3H_2O}$. Even though "
        "ethanol's own formula contains one oxygen atom, the combustion still needs "
        "a supply of oxygen gas — and counting atoms shows why. On the product "
        "side, 2 molecules of $\\mathrm{CO_2}$ need 4 oxygen atoms, and 3 molecules "
        "of $\\mathrm{H_2O}$ need 3 more, so a total of 7 oxygen atoms are needed "
        "by the products. The ethanol molecule itself supplies only 1 of those 7 "
        "oxygen atoms. The remaining 6 oxygen atoms (which is 3 molecules of "
        "$\\mathrm{O_2}$) must come from external oxygen gas. So the one oxygen "
        "atom built into ethanol contributes only a small share of what the "
        "combustion needs; the external $\\mathrm{O_2}$ does most of the work."
    ),
    "EXAM-C11-06-1": (
        "(a) A monomer is a small molecule that can join with many copies of itself "
        "to form a long chain called a polymer. "
        "(b) The equation for the addition polymerisation of ethene is: "
        "$n\\,\\mathrm{CH_2=CH_2} \\rightarrow [-\\mathrm{CH_2-CH_2}-]_n$. "
        "On the left, the monomer ethene is shown with its C=C double bond, and the "
        "$n$ coefficient indicates that many monomer molecules take part. On the "
        "right, the repeat unit is drawn inside square brackets: the double bond "
        "has opened up to a single bond, and two open-ended bonds now cross the "
        "brackets to show where the chain continues to the next unit. The "
        "subscript $n$ outside the brackets means that same repeat unit appears "
        "many times along the polymer chain."
    ),
    "EXAM-C11-06-2": (
        "(a) The two open bonds that cross the brackets are the signature of an "
        "addition polymerisation: they are where the C=C double bond of the "
        "monomer was opened up to make the chain. Closing those two open bonds "
        "back into a double bond between the same two carbons gives the structure "
        "$\\mathrm{CH_2=CH-CH_3}$, which is propene — so propene is the monomer. "
        "(b) Checking atom counts: the repeat unit $-\\mathrm{CH_2-CHCH_3-}$ "
        "contains 3 carbons and $(2+1+3)=6$ hydrogens — so 3 C and 6 H. The "
        "deduced monomer propene has molecular formula $\\mathrm{C_3H_6}$, which "
        "is also 3 C and 6 H. The two atom counts match exactly, which confirms "
        "the deduction: addition polymerisation does not add or lose any atoms, "
        "just rearranges bonds, so the repeat unit must have the same atoms as "
        "the monomer that made it — and here it does."
    ),
    "EXAM-C11-07-1": (
        "(a) One key difference is that in addition polymerisation the monomers "
        "simply join together with no other molecule released — only the C=C "
        "double bond opens up, and no atoms are lost. In condensation "
        "polymerisation, every time two monomers join a small molecule (often "
        "water) is released as a by-product, and the join is made at specific "
        "functional groups rather than at a double bond. "
        "(b) The linkage found repeatedly in nylon's structure is the amide "
        "linkage. Its general form is $-\\mathrm{CO-NH}-$ (a carbonyl carbon "
        "bonded to a nitrogen that still carries a hydrogen), which can "
        "equivalently be written $-\\mathrm{NH-CO}-$ depending on which "
        "direction the chain is being read."
    ),
    "EXAM-C11-07-2": (
        "(a) The first amide linkage is the internal one, sitting between the "
        "central $-(\\mathrm{CH_2})_6-$ chain and the central "
        "$-(\\mathrm{CH_2})_4-$ chain, with the $-\\mathrm{NH-CO}-$ group linking "
        "them. The second amide linkage is the one that crosses the bracket "
        "boundary — it reaches from the end of one repeat unit to the start of "
        "the next, where the right-hand $-\\mathrm{CO}-$ joins the "
        "$-\\mathrm{NH}-$ of the following unit. "
        "(b) Nylon cannot have formed by addition polymerisation because an "
        "addition polymer's main chain contains only carbon atoms, formed by "
        "opening up C=C double bonds. Nylon's main chain, however, contains "
        "amide linkages with nitrogen and oxygen atoms built into the backbone. "
        "These amide groups only form by condensation polymerisation — where "
        "two different monomers (a diamine and a dicarboxylic acid) join with "
        "the release of a water molecule at each junction. That reaction cannot "
        "happen just by opening a C=C bond. "
        "(c) A valid repeat-unit boundary must cut the chain at two equivalent "
        "points exactly one full repeat apart, so that if many identical copies "
        "of the repeat unit are placed end-to-end, they would exactly reconstruct "
        "the real chain. Here the brackets cut across an amide C–N bond on each "
        "end at equivalent positions, so stacking copies of this repeat unit "
        "faithfully reproduces the actual nylon-6,6 chain."
    ),
}


BUNDLES = [
    "bundles/gcse_ciencias_chem__U10_Environmental_Chemistry.json",
    "bundles/gcse_ciencias_chem__U11_Organic_Chemistry.json",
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
