"""Chemistry U04 (9) + U05 (7) + U06 (8) = 24 full_solution narrados."""
import json, os, shutil
from datetime import datetime

ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

FS = {
    # U04 Electrochemistry
    "EXAM-C04-01-1": (
        "(a) The anode is the positive electrode in electrolysis: it is defined as the "
        "electrode connected to the positive terminal of the power supply, so that it "
        "attracts the negative ions in the electrolyte. "
        "(b) Opposite charges attract, so the positive lithium ions $\\mathrm{Li^+}$ "
        "are pulled toward the negative electrode (the cathode), and the negative "
        "chloride ions $\\mathrm{Cl^-}$ are pulled toward the positive electrode "
        "(the anode). "
        "(c) Solid lithium chloride would not work as the electrolyte because "
        "electrolysis relies on ions moving between the electrodes to carry the charge. "
        "In the solid, the $\\mathrm{Li^+}$ and $\\mathrm{Cl^-}$ ions are locked in "
        "fixed positions in the lattice; they cannot move anywhere, so no current flows "
        "and no reaction takes place. Melting the salt breaks the lattice down and "
        "frees the ions, which is why the molten form conducts and electrolyses "
        "whereas the solid does not."
    ),
    "EXAM-C04-01-2": (
        "The arrow is wrong because electrons do not travel through the electrolyte "
        "at all. In the electrolyte, charge is carried by ions — the positive ions "
        "drift toward the cathode and the negative ions drift toward the anode, and "
        "together they complete the circuit through the liquid. In the external "
        "wires and inside the power supply, by contrast, charge is carried by "
        "electrons flowing along the metal. The arrow mixes these two routes up by "
        "showing electrons inside the liquid, which is not where electrons travel."
    ),
    "EXAM-C04-02-1": (
        "(a) In molten lead(II) bromide the only ions present are $\\mathrm{Pb^{2+}}$ "
        "and $\\mathrm{Br^-}$. At the cathode, lead ions gain electrons and are "
        "discharged as liquid lead metal: "
        "$\\mathrm{Pb^{2+} + 2e^- \\rightarrow Pb}$. At the anode, bromide ions lose "
        "electrons and are discharged as bromine: "
        "$\\mathrm{2Br^- \\rightarrow Br_2 + 2e^-}$. "
        "(b) With dilute sulfuric acid, hydrogen gas forms at the cathode and oxygen "
        "gas forms at the anode. "
        "(c) The explaining difference is the presence of water. Molten lead(II) "
        "bromide contains no water at all, so there are no $\\mathrm{H^+}$ or "
        "$\\mathrm{OH^-}$ ions available — only the $\\mathrm{Pb^{2+}}$ and "
        "$\\mathrm{Br^-}$ from the salt can be discharged. In dilute sulfuric acid, "
        "water is the bulk solvent, so its $\\mathrm{H^+}$ and $\\mathrm{OH^-}$ ions "
        "are present and these are what get discharged as hydrogen and oxygen."
    ),
    "EXAM-C04-02-2": (
        "(a) The student is incorrect. "
        "(b) The actual product at the cathode is hydrogen gas, not sodium metal. "
        "(c) In concentrated aqueous sodium chloride, two different positive ions are "
        "present at the cathode: sodium ions, $\\mathrm{Na^+}$, from the salt, and "
        "hydrogen ions, $\\mathrm{H^+}$, from the water. When two cations compete at "
        "the cathode, the less reactive one is preferentially discharged. Sodium is "
        "far more reactive than hydrogen (it is high in the reactivity series, "
        "hydrogen is below it), so hydrogen is the less reactive of the two and "
        "gets discharged first. That is why the cathode produces hydrogen gas, and "
        "the sodium ions remain in solution."
    ),
    "EXAM-C04-02-3": (
        "(a) At the cathode, colourless bubbles of gas form steadily on the electrode "
        "surface (effervescence). The gas collected is hydrogen. "
        "(b) At the anode, bubbles of a pale yellow-green (or green-tinged) gas "
        "appear, and a sharp, choking smell is noticed near the anode. The gas is "
        "chlorine. "
        "(c) To confirm chlorine, hold a piece of damp (blue or red) litmus paper "
        "just above the anode gas. Chlorine turns the paper red briefly (because "
        "it reacts with the water to form an acidic solution) and then bleaches it "
        "white — the bleaching is the confirming result, unique to chlorine among "
        "common gases."
    ),
    "EXAM-C04-03-1": (
        "(a) At the cathode, copper ions from the solution are reduced to copper "
        "metal, which plates out on the electrode: "
        "$\\mathrm{Cu^{2+} + 2e^- \\rightarrow Cu}$. "
        "(b) At the anode the copper electrode itself dissolves — the metal atoms "
        "lose two electrons each and go into solution as ions: "
        "$\\mathrm{Cu \\rightarrow Cu^{2+} + 2e^-}$. The anode is not inert here, "
        "it is actively being used up. "
        "(c) The blue colour comes from $\\mathrm{Cu^{2+}}$ ions in solution, so its "
        "intensity depends on how many $\\mathrm{Cu^{2+}}$ ions are present. At the "
        "cathode, every copper ion that is discharged removes one $\\mathrm{Cu^{2+}}$ "
        "from the solution. At the anode, every copper atom that dissolves adds one "
        "$\\mathrm{Cu^{2+}}$ to the solution. Both processes transfer exactly 2 "
        "electrons per copper atom, so copper is added to the solution at exactly "
        "the same rate as it is removed. The $\\mathrm{Cu^{2+}}$ concentration "
        "stays constant, and so does the blue colour."
    ),
    "EXAM-C04-03-2": (
        "The claim is wrong because electrons cannot be created from nothing — "
        "charge is conserved. In any electrolysis cell, the electrons used at the "
        "cathode to reduce ions are not manufactured there; they are delivered to "
        "the cathode by the external wire from the power supply. Those electrons "
        "were themselves pulled out of the anode, where they are released by the "
        "simultaneous oxidation reaction (either an ion losing electrons or the "
        "metal of a reactive anode dissolving). Every electron used at the cathode "
        "was supplied by the external circuit, which in turn was supplied by the "
        "anode process at the other end."
    ),
    "EXAM-C04-04-1": (
        "The two gases supplied to a hydrogen–oxygen fuel cell are hydrogen and "
        "oxygen. The useful output of the cell is electricity, which the cell "
        "delivers to an external circuit. The overall reaction is the same as "
        "combining the two gases to form water: "
        "$\\mathrm{2H_2 + O_2 \\rightarrow 2H_2O}$."
    ),
    "EXAM-C04-04-2": (
        "One advantage of a fuel-cell car is that at the point of use it produces "
        "only water — no carbon dioxide, no carbon monoxide, no oxides of nitrogen "
        "and no unburnt hydrocarbons come out of the exhaust, so local air quality "
        "is not harmed by the vehicle itself. One limitation is that the hydrogen "
        "has to be produced and distributed before the car can use it: industrial "
        "hydrogen production often still relies on fossil fuels, hydrogen is "
        "difficult to store (very low density, highly flammable) and the refuelling "
        "infrastructure is not yet widely built. 'Only water from the exhaust' is "
        "not enough to conclude there is no environmental impact because the "
        "exhaust only tells us what happens in the car itself. The whole supply "
        "chain matters: how the hydrogen was made, how it was compressed or "
        "liquefied, and how it was transported to the pump all have an "
        "environmental cost that is invisible from the exhaust pipe alone."
    ),

    # U05 Chemical Energetics
    "EXAM-C05-01-1": (
        "(a) The change in temperature is final minus initial, keeping the sign: "
        "$\\Delta T = 29.0 - 17.0 = +12.0\\,^\\circ\\mathrm{C}$. "
        "(b) The surroundings got hotter, so they gained energy; a positive "
        "$\\Delta T$ for the surroundings means the reaction gave energy out to "
        "them, which makes the reaction exothermic. "
        "(c) The energy that warmed the surroundings did not come from nowhere — "
        "it came from the chemical reaction. Thermal energy was transferred from "
        "the reacting system to the surrounding water (and container), and the "
        "water's temperature rising by 12°C is simply that transferred energy "
        "being seen as a temperature change."
    ),
    "EXAM-C05-01-2": (
        "Measure a fixed volume of water into an insulated cup (polystyrene cup "
        "with a lid is ideal) — the insulation is important because it stops "
        "thermal energy flowing in or out of the room while the measurement is "
        "taking place, so the temperature change seen is caused by the dissolving "
        "and not by the surroundings. Record the water's starting temperature with "
        "a thermometer. Add a weighed mass of the solid, stir it until all of it "
        "has dissolved, and record the temperature of the solution at a clear, "
        "consistent point (for example, at the maximum reading reached if the "
        "cup warms, or the minimum if it cools). Calculate $\\Delta T$ as final "
        "temperature minus initial temperature. If $\\Delta T$ is positive, the "
        "dissolving released energy to the water, so it is exothermic; if "
        "$\\Delta T$ is negative, the dissolving absorbed energy from the water, "
        "so it is endothermic."
    ),
    "EXAM-C05-02-1": (
        "(a) The overall energy change is products minus reactants: "
        "$\\Delta H = 170 - 130 = +40\\,\\mathrm{kJ/mol}$. "
        "(b) The positive sign means that overall energy was taken in from the "
        "surroundings during the reaction, so this reaction is endothermic. "
        "(c) The activation energy is the difference between the reactant level "
        "and the peak of the curve (the hump the reaction has to climb before it "
        "can turn into products): $E_a = 195 - 130 = 65\\,\\mathrm{kJ/mol}$."
    ),
    "EXAM-C05-02-2": (
        "Start by drawing and labelling the axes: the vertical axis is energy "
        "(in kJ/mol), and the horizontal axis is reaction progress — not time, "
        "because what matters is how far the reactants have turned into products, "
        "not when. Draw a short horizontal line on the left at the reactant "
        "energy level and label it with its numerical value. Because the reaction "
        "is exothermic, the products end up with less energy than the reactants, "
        "so draw another short horizontal line on the right lower down than the "
        "reactant line, labelled with its numerical value. Join the two levels "
        "with a smooth curve that rises to a single peak above both levels and "
        "then falls to the product level; label the peak with its value. Finally, "
        "draw two arrows. The activation energy arrow $E_a$ starts at the reactant "
        "level and ends at the peak, so it measures the energy hump the reaction "
        "has to climb before it can proceed. The overall energy change arrow "
        "$\\Delta H$ goes between the reactant and product levels, pointing "
        "downward because products are lower — the negative sign of $\\Delta H$ "
        "for an exothermic reaction has to be stated alongside the value."
    ),
    "EXAM-C05-02-3": (
        "(a) W labels the reactants, shown by their energy level on the left of "
        "the diagram; X labels the products, shown by their energy level on the "
        "right. "
        "(b) Y labels the activation energy $E_a$ — the energy barrier that has "
        "to be climbed from the reactants up to the peak before the reaction can "
        "proceed. Z labels the overall energy change of the reaction, $\\Delta H$, "
        "measured between the reactant and product levels. "
        "(c) From the energy axis: "
        "$E_a = 550 - 400 = 150\\,\\mathrm{kJ/mol}$. For "
        "$\\Delta H$, the products (280) sit below the reactants (400), so "
        "$\\Delta H = 280 - 400 = -120\\,\\mathrm{kJ/mol}$. The negative sign "
        "tells us this is an exothermic reaction."
    ),
    "EXAM-C05-03-1": (
        "(a) The overall energy change is the energy taken in by bond breaking "
        "minus the energy given out by bond making: "
        "$\\Delta H = 165 - 205 = -40$ units. "
        "(b) The negative sign means the reaction released more energy than it "
        "absorbed overall, so it is exothermic. "
        "(c) The exothermic result does not come from bond breaking releasing "
        "energy — bond breaking always absorbs energy, without exception, because "
        "pulling apart atoms that are attracted to one another needs energy to "
        "be put in. What makes this reaction exothermic overall is that the new "
        "product bonds, when they form, release more energy than the reactant "
        "bonds absorbed when they were broken. Here 205 units came out from "
        "bond making, which more than paid back the 165 units absorbed by bond "
        "breaking, leaving a 40-unit surplus that heats the surroundings."
    ),
    "EXAM-C05-03-2": (
        "The statement is wrong because breaking bonds always absorbs energy, "
        "never releases it: energy must be supplied from outside to overcome the "
        "attraction holding the bonded atoms together. Forming bonds is the "
        "opposite — it always releases energy, because as the atoms settle into "
        "a lower-energy, more stable bonded arrangement, the extra energy is "
        "given out to the surroundings. So a reaction is exothermic or "
        "endothermic overall depending on whether the energy released by bond "
        "making is greater or less than the energy absorbed by bond breaking — "
        "the two always go in opposite directions."
    ),

    # U06 Chemical Reactions
    "EXAM-C06-01-1": (
        "Heating the hydrated crystals is a chemical change. In the blue hydrated "
        "crystals, water molecules are chemically bonded into the structure of "
        "the solid; they are not just sitting there as a mixture. Heating gives "
        "enough energy to break those bonds, so the water molecules leave the "
        "solid as vapour (which condenses as drops on the cooler part of the "
        "tube) and a new substance is left behind: white anhydrous copper(II) "
        "sulfate, which has a different formula, different colour and different "
        "properties from the blue hydrated solid. Making a new substance with "
        "new properties is the definition of a chemical change. The fact that "
        "adding water back turns the solid blue again does not make the process "
        "physical: it is a reversible chemical reaction, and the warmth given "
        "out when the blue hydrated form regenerates is clear evidence that new "
        "bonds are forming — another chemical change going the other way."
    ),
    "EXAM-C06-01-2": (
        "Burning magnesium is a chemical change because the solid product, "
        "magnesium oxide, has a different chemical identity from the starting "
        "magnesium ribbon: the formula changes from Mg to MgO, which is a "
        "completely different compound with different properties. Making a new "
        "substance means a chemical change has taken place. The mass of solid "
        "rose from 0.24 g to 0.40 g not because matter was created, but because "
        "the magnesium combined with oxygen from the surrounding air during the "
        "burning. That oxygen was not on the balance when it was in the air, "
        "but once it is chemically bonded into the solid product, it is being "
        "weighed. The extra 0.16 g is just the mass of the oxygen now trapped "
        "in the MgO. No mass has been created overall — the oxygen simply moved "
        "from the gas phase into the solid product, and if it had been "
        "accounted for in the air beforehand, the total mass would be unchanged."
    ),
    "EXAM-C06-02-1": (
        "The mean rate over the first 15 s is the change in gas volume divided "
        "by the time taken: "
        "$(27.1 - 0)\\,\\mathrm{cm^3} \\div 15\\,\\mathrm{s} = 1.8\\,\\mathrm{cm^3/s}$. "
        "The mean rate between 45 s and 90 s uses the same formula for that "
        "interval: $(58.4 - 50.1)\\,\\mathrm{cm^3} \\div (90-45)\\,\\mathrm{s} = "
        "8.3\\,\\mathrm{cm^3} \\div 45\\,\\mathrm{s} = 0.18\\,\\mathrm{cm^3/s}$ — "
        "about ten times slower. The two rates differ because the reaction slows "
        "down as it proceeds. The hydrochloric acid is being used up, so its "
        "concentration drops over time. Fewer acid particles in the solution "
        "means fewer collisions per second between acid and magnesium, which "
        "means fewer successful collisions per second, so the rate falls as "
        "the reaction goes on."
    ),
    "EXAM-C06-02-2": (
        "The test is not fair, because the student has changed two variables at "
        "once, not just one. Between the two runs, the form of the solid changes "
        "(powder vs. marble chips — the surface-area variable being studied), "
        "but the acid concentration also changes "
        "(from 1.0 mol/dm³ to 2.0 mol/dm³). "
        "The powder run was faster, but we cannot say whether that was because "
        "of the larger surface area, the higher acid concentration, or both — "
        "the experiment does not isolate the effect of surface area. To make it "
        "a fair test of surface area, the same acid concentration (and the same "
        "acid volume and temperature) must be used in both runs, so that the "
        "only thing differing between powder and chips is the form of the solid."
    ),
    "EXAM-C06-03-1": (
        "Crushing the marble into smaller chips exposes a much larger total "
        "surface area for the same mass of marble, because atoms and particles "
        "that used to be hidden inside the chips are now also at the outside "
        "where the acid can reach them. With a larger surface area, more acid "
        "particles can be in contact with the marble at any one moment, so there "
        "are more collisions between acid and marble particles every second. "
        "More collisions per second means more successful reactions per second, "
        "which is a faster rate — the graph of gas volume against time is "
        "steeper at the start. The final (total) volume of gas collected, "
        "however, is unchanged: the amount of marble available to react is set "
        "by the mass, and the mass is the same in both runs. Crushing changes "
        "how fast the reaction happens, not how much gas it can ultimately "
        "produce."
    ),
    "EXAM-C06-03-2": (
        "A catalyst works by providing an alternative reaction pathway that has "
        "a lower activation energy than the uncatalysed route. At a given "
        "temperature, the particles have a certain spread of energies; with a "
        "lower activation energy barrier, a much larger fraction of the "
        "colliding particle pairs have enough energy to react successfully, so "
        "the number of successful collisions per second goes up and the overall "
        "rate of decomposition increases — sometimes dramatically. Two things "
        "about the reaction that stay unchanged when the catalyst is used: the "
        "products are still water and oxygen in the same ratio (the catalyst "
        "doesn't change what is made, only how quickly); and the catalyst itself "
        "is not consumed — at the end of the reaction the mass and chemical "
        "identity of the manganese(IV) oxide are exactly the same as at the "
        "start. The overall energy change $\\Delta H$ is also unchanged, because "
        "only the path between reactants and products is altered, not the start "
        "or end points."
    ),
    "EXAM-C06-04-1": (
        "Iron(III) oxide ($\\mathrm{Fe_2O_3}$) is reduced, because it loses "
        "oxygen during the reaction — the Fe in it goes from being combined with "
        "oxygen to being plain Fe metal. Carbon monoxide (CO) is oxidised, "
        "because it gains oxygen — each CO molecule picks up an extra oxygen to "
        "become $\\mathrm{CO_2}$. These two go together: oxidation and reduction "
        "always happen as a pair, because the oxygen one species gives up is "
        "exactly the oxygen the other species takes on. The oxidising agent is "
        "whatever causes the oxidation of something else, which means it is the "
        "species that supplies the oxygen — here that is iron(III) oxide. "
        "(The iron(III) oxide is itself reduced in the process, as it hands over "
        "its oxygen to CO.)"
    ),
    "EXAM-C06-04-2": (
        "The oxidation half-equation is for zinc losing electrons: "
        "$\\mathrm{Zn \\rightarrow Zn^{2+} + 2e^-}$. "
        "The reduction half-equation is for copper(II) ions gaining those "
        "electrons: $\\mathrm{Cu^{2+} + 2e^- \\rightarrow Cu}$. "
        "The zinc equation is oxidation (losing electrons is oxidation); the "
        "copper equation is reduction (gaining electrons is reduction). "
        "The sulfate ion, $\\mathrm{SO_4^{2-}}$, does not appear in either "
        "half-equation because its charge, and therefore its oxidation state, "
        "does not change during the reaction — it goes in as $\\mathrm{SO_4^{2-}}$ "
        "and comes out as $\\mathrm{SO_4^{2-}}$, with no electrons transferred. "
        "A half-equation only shows species that actually gain or lose electrons; "
        "spectator ions like sulfate, which just balance the charges in solution "
        "without taking part in the electron transfer, are left out."
    ),
}


BUNDLES = [
    "bundles/gcse_ciencias_chem__U04_Electrochemistry.json",
    "bundles/gcse_ciencias_chem__U05_Chemical_Energetics.json",
    "bundles/gcse_ciencias_chem__U06_Chemical_Reactions.json",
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
                if qid not in FS:
                    continue
                fs = q.get("full_solution")
                is_empty = (fs is None
                            or (isinstance(fs, str) and len(fs.strip()) < 20)
                            or (isinstance(fs, list) and sum(len(str(x)) for x in fs) < 20))
                if not is_empty:
                    print(f"  SKIP {qid}: ya tiene FS")
                    continue
                q["full_solution"] = FS[qid]
                applied[qid] = len(FS[qid])
                not_found.discard(qid)
        with open(b_path, "wb") as f:
            f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))
        print(f"[{b_rel}] backup: {os.path.basename(bak)}")

    print(f"\n=== Resumen ===")
    print(f"  FS aplicados: {len(applied)}")
    for qid, L in sorted(applied.items()):
        print(f"    {qid}: {L} chars")
    if not_found:
        print(f"  NO ENCONTRADOS: {sorted(not_found)}")


if __name__ == "__main__":
    main()
