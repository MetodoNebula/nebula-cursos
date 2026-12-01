"""Añade full_solution narrados a las 23 preguntas de examen sin FS en Chemistry
U01 (States of Matter — 10) y U02 (Atoms, Elements and Bonding — 13).

Voz: profesor que explica el por qué de cada paso, no plantilla mark-scheme-to-prose.
Cada respuesta cubre todos los bullets del mark scheme existente, en prosa que
suena a cómo lo escribiría un alumno de grado 8-9.

SAFETY: sólo sobrescribe si el FS actual está vacío (<20 chars) — no toca nada
escrito por un humano.
"""
import json
import os
import shutil
from datetime import datetime

ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

FULL_SOLUTIONS = {
    # ---------------- U01: States of Matter ----------------
    "EXAM-STATES-01-1": (
        "In a gas, the particles are spread far apart with a lot of empty space between "
        "them — most of the cylinder's volume is actually empty space, not matter. When "
        "the gas is compressed, the particles are simply pushed closer into that empty "
        "space, which is why the volume can shrink enormously without anything dramatic "
        "happening to the particles themselves. In a liquid, by contrast, the particles "
        "are already touching each other: their spacing is much more like that of a solid "
        "than of a gas, with only tiny gaps between neighbours. Those tiny gaps leave "
        "almost nothing to close up, so pushing the piston harder cannot shrink the liquid "
        "noticeably — there is simply no empty space to remove."
    ),
    "EXAM-STATES-02-1": (
        "The temperature of a substance is a measure of the average motion (kinetic) "
        "energy of its particles, so the temperature only rises when that average motion "
        "energy rises. During melting, energy is still arriving from the heater at the "
        "same steady rate, but the energy is not going into speeding up the particles — "
        "it is going into pulling the particles apart against the attractions that held "
        "them in a fixed, ordered solid arrangement. Just enough attraction is overcome "
        "for the particles to slip past one another instead of sitting in fixed positions "
        "(the regular solid pattern breaks down), but the attractions are not removed "
        "completely: the particles are still close together as a liquid. While all of "
        "this is happening, the particles' average motion energy stays the same, so the "
        "temperature does not rise. Only once every last bit of the solid has melted does "
        "the incoming energy go back into speeding up the particles, and the temperature "
        "begins to climb again."
    ),
    "EXAM-STATES-02-2": (
        "Evaporation happens only at the liquid's surface: only the particles right at "
        "the surface can escape into the air above, and they can do this at any "
        "temperature as long as a few of them happen to have enough energy to break "
        "free. Evaporation therefore goes on over a wide range of temperatures, well "
        "below the boiling point. Boiling, by contrast, happens throughout the whole "
        "bulk of the liquid, because bubbles of vapour form inside the liquid as "
        "particles escape from within it rather than only from its surface. This only "
        "happens once the temperature reaches the liquid's boiling point for the "
        "surrounding pressure — below that temperature the particles inside the liquid "
        "cannot push outward strongly enough to form a bubble against the external "
        "pressure, so boiling simply does not occur."
    ),
    "EXAM-STATES-03-1": (
        "Between 3 and 7 minutes the heating curve is flat at 20°C, which tells us two "
        "things at once. First, this is a change-of-state section, so both the solid "
        "and the liquid state of the substance are present together — not just one or "
        "the other. Second, energy is still entering the substance the whole time from "
        "the heater, at the same rate as before (the heater has not been turned off). "
        "The temperature nevertheless stays constant at 20°C because that incoming "
        "energy is not raising the average motion energy of the particles; it is being "
        "used to overcome some of the attractive forces between particles, freeing them "
        "from their solid positions so they can slip past one another as a liquid. Only "
        "once all the solid has melted will the incoming energy begin to raise the "
        "temperature again."
    ),
    "EXAM-STATES-03-2": (
        "A cooling curve shows the substance losing energy to its surroundings the whole "
        "time — on both sloped sections and flat plateaus. On a sloped section, the "
        "energy that leaves comes from the particles' own motion: as they transfer "
        "energy to the cooler surroundings, their average motion energy falls and the "
        "temperature drops along with it. On a plateau, the sample is undergoing a "
        "change of state, so two states coexist — gas and liquid during condensing, or "
        "liquid and solid during freezing. Here the energy that leaves is released "
        "because the attractive forces are pulling the particles into a more ordered "
        "arrangement, and the energy given up by those attractions reforming is what is "
        "transferred to the surroundings. Because the particles' own motion energy is "
        "not what is being removed, the average motion energy stays the same and so "
        "does the temperature — right until the change of state is complete for the "
        "whole sample, at which point the plateau ends and the temperature begins to "
        "fall again on the next sloped section. Energy is always leaving; a rising "
        "temperature is never needed to show that."
    ),
    "EXAM-STATES-03-3": (
        "(a) The flat section of the graph sits at 70°C, so that is the freezing point "
        "of stearic acid — the temperature at which the liquid turns into the solid. "
        "(b) At 8 minutes we are partway through the flat section, which is where the "
        "change of state is taking place — so both the solid and the liquid state of "
        "stearic acid are present together at that moment. "
        "(c) The flat section runs from 4 minutes to 12 minutes, so the time taken for "
        "the sample to freeze completely is $12-4=8$ minutes. "
        "(d) The temperature stays constant through the flat section even though the "
        "sample is still losing energy to the cooler air around it, because that energy "
        "is not being taken from the particles' average motion energy. Instead, it is "
        "released as the particles are pulled into stearic acid's fixed, ordered solid "
        "arrangement by attractive forces. The temperature therefore stays constant "
        "until the whole sample has finished freezing, after which it begins to fall "
        "again."
    ),
    "EXAM-STATES-04-1": (
        "Warming the gas raises the average kinetic (motion) energy of its particles, "
        "which means on average the particles move faster. Faster particles collide "
        "with the cylinder walls more often and strike with greater force at each "
        "collision, so the total force the gas delivers to every square centimetre of "
        "wall goes up. In a rigid cylinder the walls cannot move outward to give the "
        "particles more room — the volume is fixed — so there is nowhere for that "
        "extra collision force to go. All of it registers on the walls as a higher "
        "pressure, which is what the pressure gauge reads."
    ),
    "EXAM-STATES-04-2": (
        "(i) When the gas is heated at roughly constant external pressure, its "
        "particles speed up and so collide with the movable boundary more often and "
        "with more force. The boundary is pushed outward until it has moved far enough "
        "that the collision rate against it drops back down to match the unchanged "
        "external pressure. So the gas's volume increases. "
        "(ii) When the external pressure is increased at constant temperature, the "
        "boundary is pushed inward because the outside now pushes harder than the "
        "inside. As the volume shrinks, the same number of particles are confined into "
        "a smaller space, which means they strike the boundary more often per second. "
        "The boundary is pushed in until the collision frequency against it matches "
        "the new, larger external pressure, so the gas settles at a smaller volume."
    ),
    "EXAM-STATES-05-1": (
        "Gas particles are constantly moving at high speeds in completely random "
        "directions — there is no single direction of flow. At the start, there are "
        "far more particles of the released gas in one corner than anywhere else, so "
        "purely by counting, more of them move outward (into the emptier room) than "
        "move back (into the already crowded corner). Over time, this one-way bias "
        "thins the corner and fills the rest of the room until the particles are "
        "evenly distributed. The particles never come to rest once the spread is "
        "complete, however: they are still moving at the same random high speeds in "
        "all directions. The difference is that now, on average, as many particles "
        "leave any small region as enter it, so the number in each region stays the "
        "same. This is a dynamic balance, not stillness."
    ),
    "EXAM-STATES-05-2": (
        "The relative molecular mass of HCl is $M_r(\\mathrm{HCl})=1+35.5=36.5$, and "
        "for HBr it is $M_r(\\mathrm{HBr})=1+80=81$. At the same temperature, the "
        "particles of both gases carry the same average kinetic energy — temperature "
        "is a measure of exactly that. Kinetic energy depends on both mass and speed, "
        "so if two gases share the same kinetic energy but HCl particles are lighter, "
        "their speed must be higher on average. The lighter gas (HCl) therefore moves "
        "faster and diffuses faster. For this comparison to be fair, another condition "
        "besides temperature must be held constant — most simply, both gases should "
        "be diffusing in identical tubes (same length and diameter) through still, "
        "draught-free air, so the only thing that differs between the two tests is "
        "the molecular mass of the gas."
    ),

    # ---------------- U02: Atoms, Elements and Bonding ----------------
    "EXAM-C02-01-1": (
        "Sample (ii), ammonia ($\\mathrm{NH_3}$), is different from (i) and (iii) "
        "because it is a compound: it contains two different elements (nitrogen and "
        "hydrogen) chemically bonded together in a fixed ratio of one nitrogen to "
        "three hydrogens, so every particle in the jar is an identical $\\mathrm{NH_3}$ "
        "molecule holding both elements together by covalent bonds. Samples (i) and "
        "(iii) contain no new compound at all — the nitrogen in both of them is still "
        "just nitrogen, and the hydrogen in (iii) is still just hydrogen, with no bonds "
        "joining the two elements. Jar (i) has only one type of particle present "
        "($\\mathrm{N_2}$), while jar (iii) has two separate types mixed together "
        "($\\mathrm{N_2}$ and $\\mathrm{H_2}$). To tell (i) and (iii) apart without a "
        "chemical test, a good physical method is to compare their densities on a "
        "balance: hydrogen is much less dense than nitrogen, so the mixture (iii) "
        "comes out noticeably less dense than pure nitrogen (i)."
    ),
    "EXAM-C02-01-2": (
        "Filtering separates by particle size: particles that are too big to fit "
        "through the holes in the filter paper stay behind, while smaller ones "
        "(including the dissolved particles and the water molecules) pass through. "
        "Separating by size is a physical property of the particles, not a chemical "
        "one, so none of the chemical bonds inside the sand's particles is broken by "
        "the paper — the sand that is caught is the same sand that went in. In the "
        "evaporation step, the water is removed by giving the water molecules enough "
        "energy to leave as vapour, but the bonds inside the dissolved solid's "
        "particles are much stronger than the forces between water molecules and are "
        "not broken by this energy input. So the dissolved solid is left behind "
        "unchanged, just no longer surrounded by water. No new substance forms at "
        "either step, which is the hallmark of a physical change — both filtering and "
        "evaporation are physical, not chemical, processes."
    ),
    "EXAM-C02-02-1": (
        "(a) The proton number of calcium is 20, so the atom has 20 protons. For a "
        "neutral atom the number of electrons has to equal the number of protons, so "
        "there are also 20 electrons. The mass number counts protons plus neutrons as "
        "40, so the number of neutrons is $40-20=20$. "
        "(b) Filling the electron shells in order (2 in the first, then 8, then 8, "
        "then whatever is left in the fourth) gives the configuration 2,8,8,2 — the "
        "outer shell holds two electrons. "
        "(c) The $\\mathrm{Ca^{2+}}$ ion has lost 2 electrons from the calcium atom, "
        "so it has $20-2=18$ electrons left. Its proton number does not change, "
        "because forming an ion only involves losing or gaining electrons from the "
        "outer shell — the nucleus, where the protons sit, is not disturbed. So the "
        "ion still has 20 protons, which is still the atomic identity of calcium; it "
        "is just a calcium atom with two of its electrons missing."
    ),
    "EXAM-C02-02-2": (
        "Isotopes are atoms of the same element that have the same proton number but "
        "different numbers of neutrons. Boron has proton number 5, so every boron atom "
        "has 5 protons. Boron-10 has mass number 10, which means it has $10-5=5$ "
        "neutrons, while boron-11 has mass number 11, which means $11-5=6$ neutrons — "
        "same element, different neutron count. The chemistry of the two isotopes is "
        "identical, because chemical reactions depend on the outer electrons and both "
        "isotopes have the same electron configuration (2,3). Their physical "
        "properties differ in anything that depends on mass: for instance, "
        "boron-11 atoms are slightly heavier than boron-10 atoms, so pure boron-11 is "
        "very slightly denser than pure boron-10, and the two isotopes also diffuse at "
        "slightly different rates at the same temperature."
    ),
    "EXAM-C02-03-1": (
        "(a) Magnesium's proton number is 12, so its electron configuration is 2,8,2 "
        "(two electrons sitting in the outer shell). Chlorine's proton number is 17, "
        "so its configuration is 2,8,7 (seven electrons in the outer shell, one "
        "short of a full shell). "
        "(b) Magnesium has 2 electrons too many for a full outer shell, and each "
        "chlorine has only 1 electron too few, so one magnesium atom can satisfy "
        "two chlorine atoms by giving one of its outer electrons to each. Magnesium "
        "loses both outer electrons to become $\\mathrm{Mg^{2+}}$, with the "
        "configuration 2,8 and a charge of $+2$ (because it now has 2 fewer electrons "
        "than protons). Each chlorine gains one electron and becomes $\\mathrm{Cl^-}$, "
        "with configuration 2,8,8 and a charge of $-1$. "
        "(c) The compound as a whole must be electrically neutral, and each "
        "$\\mathrm{Mg^{2+}}$ needs two $\\mathrm{Cl^-}$ ions to cancel its charge "
        "(+2 balanced by two $-1$ gives zero). So the formula is "
        "$\\mathrm{MgCl_2}$."
    ),
    "EXAM-C02-03-2": (
        "Lead bromide is an ionic compound made of positive $\\mathrm{Pb^{2+}}$ ions "
        "and negative $\\mathrm{Br^-}$ ions. Electrical conduction in ionic compounds "
        "works by the ions themselves carrying charge as they move, so conduction "
        "needs ions that are free to move. In the solid state, the "
        "$\\mathrm{Pb^{2+}}$ and $\\mathrm{Br^-}$ ions are locked rigidly in their "
        "positions in the lattice, held in place by strong electrostatic attractions "
        "between opposite charges. They cannot move anywhere, so there is nothing to "
        "carry the current and the meter reads zero. When the lead bromide melts, "
        "those lattice attractions are overcome and the structure breaks down. The "
        "ions themselves are all still there — melting destroys no particles — but "
        "they are now free to move within the liquid, so when a voltage is applied "
        "they drift toward the opposite electrode and carry the current, which the "
        "meter picks up. The ions were present in both states; what changed on "
        "melting was their freedom to move."
    ),
    "EXAM-C02-03-3": (
        "(a) The magnesium ion is drawn with an empty outer shell, because both of "
        "its outer electrons have been transferred away — the shell beneath, with "
        "eight electrons, is now the outermost. Square brackets go round the whole "
        "ion with '$2+$' written outside at the top right. The oxide ion is drawn "
        "with eight outer-shell electrons: the two electrons transferred from "
        "magnesium are drawn as dots (keeping the same symbol as magnesium's "
        "electrons), and the other six — the ones oxygen already had — are drawn as "
        "crosses. Square brackets enclose the oxide ion with '$2-$' written outside. "
        "(b) Each $\\mathrm{Mg^{2+}}$ ion (charge $+2$) is balanced by one "
        "$\\mathrm{O^{2-}}$ ion (charge $-2$), so the ions combine in a 1 : 1 ratio "
        "and the formula is $\\mathrm{MgO}$."
    ),
    "EXAM-C02-04-1": (
        "(a) The dot-and-cross diagram for water has oxygen at the centre with its "
        "six outer electrons. Each hydrogen brings a single electron, which pairs up "
        "with one of oxygen's to form a shared pair — one O–H covalent bond on each "
        "side of the oxygen. Each bond is drawn as a dot (from H) next to a cross "
        "(from O). Oxygen's remaining four outer electrons sit as two unshared pairs "
        "(lone pairs) that are not involved in bonding. "
        "(b) In words, this means the oxygen atom has 2 bonding pairs (one for each "
        "O–H bond) and 2 lone pairs. "
        "(c) When water boils, the O–H covalent bonds inside each water molecule are "
        "not broken — the water molecules leave the liquid intact. What is broken "
        "when water boils is only the weak intermolecular forces that hold separate "
        "water molecules to one another, and these are much weaker than full "
        "covalent bonds. Sodium chloride has no small molecules at all: it is a "
        "giant ionic lattice held together by many strong electrostatic attractions "
        "between $\\mathrm{Na^+}$ and $\\mathrm{Cl^-}$ ions. Melting or boiling it "
        "requires every one of those strong attractions to be overcome throughout "
        "the whole lattice, which takes far more energy than overcoming water's "
        "weak intermolecular forces — so sodium chloride has a much higher boiling "
        "point."
    ),
    "EXAM-C02-04-2": (
        "In a covalent bond, the shared pair of electrons may not belong to a single "
        "atom, but it is still fixed in place between the two specific atoms that it "
        "bonds together — the electrons are localised to that one pair of neighbours. "
        "Electrical conduction, by contrast, requires charge carriers that can travel "
        "freely through the whole substance: either mobile ions, as in a melted "
        "ionic compound, or delocalised electrons that can roam, as in a metal. A "
        "simple molecular liquid has neither of these — no ions, and no delocalised "
        "electrons. All its charge is tied down inside localised bonds within each "
        "molecule. With no mobile charge available to move when a voltage is applied, "
        "there is nothing to carry a current, and the liquid does not conduct."
    ),
    "EXAM-C02-05-1": (
        "(a) In diamond, each carbon atom is bonded to four other carbons by strong "
        "covalent bonds, arranged in a three-dimensional network that extends "
        "throughout the whole crystal. Every one of carbon's four outer electrons is "
        "used in these four bonds, so none are left free. "
        "(b) In graphite, each carbon atom is bonded to only three other carbons, "
        "and the atoms form flat hexagonal layers that stack above one another. "
        "That uses up only three of carbon's four outer electrons; the fourth outer "
        "electron is not held by any single atom but is delocalised, free to move "
        "along the layer. "
        "(c) For a material to conduct electricity, mobile charge carriers are "
        "needed. Diamond uses every one of its outer electrons in fixed, localised "
        "covalent bonds, so no electrons are free to move anywhere and diamond "
        "cannot carry a current. Graphite's delocalised fourth electron per carbon, "
        "however, can move freely along the layer when a voltage is applied, "
        "carrying charge through the material. The difference between the two is "
        "the presence of delocalised electrons, not the strength of the bonds "
        "(both have very strong covalent bonds)."
    ),
    "EXAM-C02-05-2": (
        "The first reason graphite is chosen is that it conducts electricity. In "
        "each hexagonal layer, each carbon atom uses only three of its four outer "
        "electrons in covalent bonds, leaving the fourth delocalised and free to "
        "move along the layer. Those mobile delocalised electrons carry the current "
        "through the graphite — the basic requirement of any electrode is that it "
        "must let the current flow. The second reason is that graphite has a very "
        "high melting point. Although each carbon forms only three bonds, those "
        "bonds are strong covalent bonds and they form a continuous, extensive "
        "network throughout every layer, so an enormous amount of energy would be "
        "needed to break the structure down. During electrolysis the electrodes can "
        "get warm, especially with high currents, and graphite's high melting point "
        "means it stays solid and stable under those conditions rather than "
        "softening or degrading."
    ),
    "EXAM-C02-06-1": (
        "(a) A typical metal has a giant lattice made of positive metal ions "
        "arranged in a regular, repeating pattern, surrounded by a 'sea' of "
        "electrons that were lost from the outer shells of those atoms. These "
        "electrons are delocalised — they do not belong to any particular ion but "
        "are free to move throughout the whole structure. The force that holds "
        "everything together is the strong electrostatic attraction between the "
        "positive metal ions and the negatively charged electron sea around them. "
        "(b) The delocalised electrons are the key to the metal conducting "
        "electricity. Because they are free to move through the whole lattice, "
        "when a voltage is applied across the metal they drift from the negative "
        "end toward the positive end. That flow of electrons through the metal is "
        "an electric current, which is why metals are very good conductors."
    ),
    "EXAM-C02-06-2": (
        "Iodine would be expected to have the lowest melting point. Iodine is a "
        "simple molecular substance made of discrete $\\mathrm{I_2}$ molecules, "
        "and although the covalent bond inside each molecule is strong, the forces "
        "between separate $\\mathrm{I_2}$ molecules are only weak intermolecular "
        "forces — and it is only these weak forces that need to be overcome to "
        "melt iodine, not the strong internal bonds. The other three (sodium "
        "chloride, diamond and iron) are all giant structures where melting means "
        "breaking enormous numbers of strong bonds throughout the whole solid, "
        "which takes far more energy. The solid that conducts electricity is "
        "iron. Its metallic structure provides delocalised electrons that are "
        "free to move through the whole lattice, so when a voltage is applied "
        "they drift along and carry the current. Sodium chloride does not "
        "conduct as a solid because, although its $\\mathrm{Na^+}$ and "
        "$\\mathrm{Cl^-}$ ions are charged, they are locked in fixed positions "
        "in the ionic lattice and cannot move. Diamond does not conduct because "
        "every one of its outer electrons is used in a localised covalent bond "
        "between two specific carbon atoms, so there are no delocalised electrons "
        "free to move and carry charge."
    ),
}


BUNDLES = [
    "bundles/gcse_ciencias_chem__U01_States_of_Matter.json",
    "bundles/gcse_ciencias_chem__U02_Atoms_Elements_and_Bonding.json",
]


def main():
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    applied = {}
    not_found = set(FULL_SOLUTIONS.keys())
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
                if qid not in FULL_SOLUTIONS:
                    continue
                fs = q.get("full_solution")
                is_empty = (
                    fs is None
                    or (isinstance(fs, str) and len(fs.strip()) < 20)
                    or (isinstance(fs, list) and sum(len(str(x)) for x in fs) < 20)
                )
                if not is_empty:
                    print(f"  SKIP {qid}: ya tiene FS no vacío")
                    continue
                q["full_solution"] = FULL_SOLUTIONS[qid]
                applied[qid] = len(FULL_SOLUTIONS[qid])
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
