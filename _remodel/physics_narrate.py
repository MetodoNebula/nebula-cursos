"""Re-escribe 15 full_solution de Physics con más narración.

Los primeros scripts (physics_u01_u02_fix.py, physics_u03_u08_fix.py) a veces
cayeron en patrón-receta: "rearrange, substitute, check". Esta versión les da
voz de profesor: el *por qué* de cada paso, conectores causales, y explicación
de qué significa el resultado, no sólo el cálculo.

SAFETY: sólo sobrescribe si el full_solution actual coincide EXACTAMENTE con
el que escribió el fix anterior (OLD_FS). Así nunca pisa contenido humano ni
contenido que ya es bueno.
"""
import json
import os
import shutil
from datetime import datetime

ROOT = os.path.expanduser("~/mnt/Nebula_Cursos_Web")

# OLD_FS: lo que escribieron los scripts anteriores. Si el FS actual coincide
# EXACTAMENTE con esto, es seguro sobrescribir con NEW_FS.
OLD_FS = {}
NEW_FS = {}

# ------------------------- EXAM-MOTION-02-1 --------------------------------
OLD_FS["EXAM-MOTION-02-1"] = (
    "(a) Only the walking legs contribute to distance walked: "
    "$5.0+4.0=9.0\\,\\mathrm{km}$. "
    "(b) The total time includes the rest: $1.0+1.0+1.0=3.0\\,\\mathrm{h}$. "
    "(c) Average speed is total distance divided by total time: "
    "$v=9.0\\div3.0=3.0\\,\\mathrm{km/h}$."
)
NEW_FS["EXAM-MOTION-02-1"] = (
    "The distance only counts ground actually covered, so the hour spent resting adds "
    "no distance at all — only the two walking legs contribute: "
    "$5.0+4.0=9.0\\,\\mathrm{km}$. The time, on the other hand, keeps running from "
    "start to finish regardless of whether the hiker is moving, so it includes the "
    "rest as well: $1.0+1.0+1.0=3.0\\,\\mathrm{h}$. Average speed is total distance "
    "divided by total time, so the hiker's average speed over the whole walk is "
    "$v=9.0\\div3.0=3.0\\,\\mathrm{km/h}$. Notice this comes out lower than the "
    "$5\\,\\mathrm{km/h}$ or $4\\,\\mathrm{km/h}$ of either walking leg on its own — "
    "that is the rest hour pulling the average down, even though it added nothing to "
    "the distance."
)

# ------------------------- EXAM-MOTION-03-1 --------------------------------
OLD_FS["EXAM-MOTION-03-1"] = (
    "(a) The distance stays at $8\\,\\mathrm{m}$ from $t=0\\,\\mathrm{s}$ to "
    "$t=6\\,\\mathrm{s}$, so the object is at rest during that interval. "
    "(b) For the rising section I use the two endpoints on that section only: "
    "$(t_1,d_1)=(6\\,\\mathrm{s},8\\,\\mathrm{m})$ and "
    "$(t_2,d_2)=(9\\,\\mathrm{s},32\\,\\mathrm{m})$. Speed = change in distance ÷ "
    "change in time = $(32-8)\\div(9-6)=24\\div3=8.0\\,\\mathrm{m/s}$."
)
NEW_FS["EXAM-MOTION-03-1"] = (
    "(a) Between $t=0\\,\\mathrm{s}$ and $t=6\\,\\mathrm{s}$ the distance does not "
    "change — it stays at $8\\,\\mathrm{m}$ throughout — so the object has not moved "
    "anywhere in those six seconds. That is the rest interval. "
    "(b) When I calculate a speed from a table, I have to pick two points that both "
    "lie on the moving part of the journey; a point from the rest section would wreck "
    "the calculation. The two endpoints of the rising section are "
    "$(t_1,d_1)=(6\\,\\mathrm{s},8\\,\\mathrm{m})$ and "
    "$(t_2,d_2)=(9\\,\\mathrm{s},32\\,\\mathrm{m})$. Speed is change in distance "
    "divided by change in time, so "
    "$v=(32-8)\\div(9-6)=24\\div3=8.0\\,\\mathrm{m/s}$."
)

# ------------------------- EXAM-MOTION-03-2 --------------------------------
OLD_FS["EXAM-MOTION-03-2"] = (
    "(a) In section 1 the distance rises steadily, so the object moves at constant "
    "speed. In section 2 the distance is unchanged, so the object is at rest. In "
    "section 3 the distance rises steadily again at a steeper rate, so the object "
    "moves at a greater constant speed than in section 1. "
    "(b) Section 1: speed = $(24-0)\\div(4-0)=24\\div4=6.0\\,\\mathrm{m/s}$. Section 3, "
    "using only its own endpoints: speed = "
    "$(40-24)\\div(9-7)=16\\div2=8.0\\,\\mathrm{m/s}$. Since $8.0>6.0$, section 3 is "
    "the faster of the two."
)
NEW_FS["EXAM-MOTION-03-2"] = (
    "(a) A distance–time graph tells its story through its slope. In section 1 the "
    "distance rises in a straight line, meaning the object covers equal distance in "
    "equal time — that is constant speed. In section 2 the line is flat: the distance "
    "is not changing, so the object has stopped and is at rest. In section 3 the "
    "distance rises in a straight line again, but the graph is visibly steeper than "
    "in section 1, which means constant speed again but at a faster pace than before. "
    "(b) I work each speed out only from that section's own endpoints, because mixing "
    "points across sections would average the rest in and give nonsense. Section 1 "
    "runs from $(0,0)$ to $(4,24)$, so its speed is "
    "$(24-0)\\div(4-0)=6.0\\,\\mathrm{m/s}$. Section 3 runs from $(7,24)$ to "
    "$(9,40)$, so its speed is "
    "$(40-24)\\div(9-7)=16\\div2=8.0\\,\\mathrm{m/s}$. Since "
    "$8.0\\,\\mathrm{m/s}>6.0\\,\\mathrm{m/s}$, section 3 is the faster section, "
    "which is exactly what the steeper slope in part (a) was telling us visually."
)

# ------------------------- EXAM-MOTION-03-3 --------------------------------
OLD_FS["EXAM-MOTION-03-3"] = (
    "(a) The cyclist is at rest from $t=5\\,\\mathrm{s}$ to $t=9\\,\\mathrm{s}$, where "
    "the distance is flat. "
    "(b) Taking two points from the first straight section — for example $(0,0)$ and "
    "$(5,20)$ — the speed is $(20-0)\\div(5-0)=4.0\\,\\mathrm{m/s}$. "
    "(c) For the final section, using its own endpoints: "
    "$(50-20)\\div(15-9)=30\\div6=5.0\\,\\mathrm{m/s}$. The final section is steeper "
    "on the graph and $5.0>4.0$, so the final section is the faster of the two."
)
NEW_FS["EXAM-MOTION-03-3"] = (
    "(a) The flat part of the graph is where the distance does not change, so the "
    "cyclist has stopped there. Reading off the start and end of that flat stretch, "
    "the rest interval runs from $t=5\\,\\mathrm{s}$ to $t=9\\,\\mathrm{s}$ — the "
    "cyclist is still for those four seconds. "
    "(b) For the first section I take the two endpoints of that straight portion, "
    "$(0,0)$ and $(5,20)$, because any pair of points on a straight line gives the "
    "same gradient and these two are the easiest to read. Speed is change in "
    "distance over change in time: "
    "$v_1=(20-0)\\div(5-0)=4.0\\,\\mathrm{m/s}$. "
    "(c) Doing the same thing for the final section, using only its own endpoints "
    "$(9,20)$ and $(15,50)$: "
    "$v_3=(50-20)\\div(15-9)=30\\div6=5.0\\,\\mathrm{m/s}$. The final section is "
    "visibly steeper than the first on the graph, which already hints that it is "
    "faster, and the calculated speeds confirm it since "
    "$5.0\\,\\mathrm{m/s}>4.0\\,\\mathrm{m/s}$."
)

# ------------------------- EXAM-MOTION-04-1 --------------------------------
OLD_FS["EXAM-MOTION-04-1"] = (
    "(a) Section 1 is horizontal, so the car moves at constant speed. In section 2 "
    "the speed rises steadily, so the car accelerates uniformly (speeding up at a "
    "constant rate). Section 3 is horizontal again at a higher value than section 1, "
    "so the car moves at a greater constant speed than before. "
    "(b) Distance in each section is the area under that part of the graph. "
    "Section 1 is a rectangle: $6\\times5=30\\,\\mathrm{m}$. Section 2 is a trapezium: "
    "$\\tfrac12(6+14)(9-5)=\\tfrac12(20)(4)=40\\,\\mathrm{m}$. Section 3 is a "
    "rectangle: $14\\times(12-9)=14\\times3=42\\,\\mathrm{m}$. "
    "(c) Total distance = $30+40+42=112\\,\\mathrm{m}$."
)
NEW_FS["EXAM-MOTION-04-1"] = (
    "(a) This is a speed–time graph, so a horizontal line means the speed is not "
    "changing — section 1 is therefore constant speed. Section 2 is a straight line "
    "sloping upward, which means the speed is increasing at a steady rate: uniform "
    "acceleration, the car is speeding up smoothly. Section 3 is horizontal again, "
    "but at a higher speed than section 1, so the car has reached a new constant "
    "speed, faster than it was going before. "
    "(b) On a speed–time graph, the distance travelled in a section is the area "
    "under that part of the graph, so each section becomes a simple shape I can find "
    "the area of. Section 1 is a rectangle of width $5\\,\\mathrm{s}$ and height "
    "$6\\,\\mathrm{m/s}$, so its area is $6\\times5=30\\,\\mathrm{m}$. Section 2 is "
    "a trapezium — the two parallel sides are the starting speed $6\\,\\mathrm{m/s}$ "
    "and the ending speed $14\\,\\mathrm{m/s}$, and the width is "
    "$9-5=4\\,\\mathrm{s}$ — so its area is "
    "$\\tfrac12(6+14)(4)=40\\,\\mathrm{m}$. Section 3 is a rectangle of width "
    "$12-9=3\\,\\mathrm{s}$ and height $14\\,\\mathrm{m/s}$, so its area is "
    "$14\\times3=42\\,\\mathrm{m}$. "
    "(c) The total distance for the whole journey is just the sum of the three "
    "section distances: $30+40+42=112\\,\\mathrm{m}$."
)

# ------------------------- EXAM-MOTION-04-3 --------------------------------
OLD_FS["EXAM-MOTION-04-3"] = (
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
)
NEW_FS["EXAM-MOTION-04-3"] = (
    "(a) Reading straight off the graph at $t=7\\,\\mathrm{s}$, the train's speed is "
    "$12\\,\\mathrm{m/s}$. "
    "(b) Between $t=10\\,\\mathrm{s}$ and $t=14\\,\\mathrm{s}$ the graph falls in a "
    "straight line from $12\\,\\mathrm{m/s}$ down to $0\\,\\mathrm{m/s}$, so the "
    "train is losing speed at a steady rate and coming to rest right at "
    "$t=14\\,\\mathrm{s}$. In other words, it is decelerating uniformly. "
    "(c) The first $4\\,\\mathrm{s}$ of the journey is a triangle on the graph — "
    "the speed starts at $0$ and climbs to $12\\,\\mathrm{m/s}$ along the slope — "
    "with base $4\\,\\mathrm{s}$ and height $12\\,\\mathrm{m/s}$. The area under this "
    "triangle is the distance covered: "
    "$\\tfrac12\\times4\\times12=24\\,\\mathrm{m}$. "
    "(d) For the full $14\\,\\mathrm{s}$ I need the three areas added together. The "
    "middle section (from $t=4\\,\\mathrm{s}$ to $t=10\\,\\mathrm{s}$) is a flat "
    "stretch at $12\\,\\mathrm{m/s}$, forming a rectangle of width $6\\,\\mathrm{s}$ "
    "and height $12\\,\\mathrm{m/s}$: area $=12\\times6=72\\,\\mathrm{m}$. The final "
    "section is the mirror of the first — another triangle, base $4\\,\\mathrm{s}$ "
    "and height $12\\,\\mathrm{m/s}$, so its area is also "
    "$\\tfrac12\\times4\\times12=24\\,\\mathrm{m}$. Adding all three: "
    "$24+72+24=120\\,\\mathrm{m}$."
)

# ------------------------- EXAM-MOTION-05-1 --------------------------------
OLD_FS["EXAM-MOTION-05-1"] = (
    "(a) Change in speed is $\\Delta v=22-4=18\\,\\mathrm{m/s}$, over "
    "$\\Delta t=6\\,\\mathrm{s}$. Acceleration is "
    "$a=\\Delta v\\div\\Delta t=18\\div6=3.0\\,\\mathrm{m/s^2}$. "
    "(b) Check by substitution: in $6\\,\\mathrm{s}$ at $3.0\\,\\mathrm{m/s^2}$ the "
    "speed gains $3.0\\times6=18\\,\\mathrm{m/s}$, so the final speed is "
    "$4+18=22\\,\\mathrm{m/s}$, which matches the given final speed."
)
NEW_FS["EXAM-MOTION-05-1"] = (
    "(a) Acceleration is how much the speed changes in a given time, so I need both "
    "the change in speed and the time over which it happened. The speed goes from "
    "$4\\,\\mathrm{m/s}$ to $22\\,\\mathrm{m/s}$, so the change is "
    "$\\Delta v=22-4=18\\,\\mathrm{m/s}$, gained over $\\Delta t=6\\,\\mathrm{s}$. "
    "Dividing: $a=\\Delta v\\div\\Delta t=18\\div6=3.0\\,\\mathrm{m/s^2}$. "
    "(b) A good way to check is to rebuild the final speed from the starting speed "
    "and the acceleration, then see whether it matches what the question gave. If the "
    "motorbike really is gaining $3.0\\,\\mathrm{m/s}$ every second, then over "
    "$6\\,\\mathrm{s}$ it picks up $3.0\\times6=18\\,\\mathrm{m/s}$. Added to the "
    "starting $4\\,\\mathrm{m/s}$, that gives a final speed of "
    "$4+18=22\\,\\mathrm{m/s}$ — exactly the value in the question, so the answer "
    "is consistent."
)

# ------------------------- EXAM-P02-01-1 -----------------------------------
OLD_FS["EXAM-P02-01-1"] = (
    "(a) Weight $W=mg=4.0\\times9.8=39.2\\,\\mathrm{N}$. "
    "(b) Mass is the amount of matter in the trolley and does not change with "
    "location, so it remains $4.0\\,\\mathrm{kg}$ in the new region. The new weight "
    "uses the local field strength: $W=mg=4.0\\times3.7=14.8\\,\\mathrm{N}$."
)
NEW_FS["EXAM-P02-01-1"] = (
    "(a) Weight is the force gravity exerts on a mass, calculated as $W=mg$. On "
    "Earth's surface, with $g=9.8\\,\\mathrm{N/kg}$, the trolley's weight is "
    "$W=4.0\\times9.8=39.2\\,\\mathrm{N}$. "
    "(b) Mass is a property of the trolley itself — just the amount of matter in it — "
    "and nothing about moving the trolley to a different place changes how much "
    "matter it is made of. So the mass is still $4.0\\,\\mathrm{kg}$ in the new "
    "region. Weight, on the other hand, depends on the gravity of the place where "
    "the object sits, so using the local field strength: "
    "$W=mg=4.0\\times3.7=14.8\\,\\mathrm{N}$. The trolley weighs less there not "
    "because it has lost any matter, but because the pull of gravity is weaker in "
    "that region."
)

# ------------------------- EXAM-P02-02-2 -----------------------------------
OLD_FS["EXAM-P02-02-2"] = (
    "(a) The volume of the solid equals the rise in the water level, since the "
    "displaced water volume equals the solid's volume: "
    "$V=66-42=24\\,\\mathrm{cm^3}$. Density is mass divided by volume: "
    "$\\rho=43.2\\div24=1.8\\,\\mathrm{g/cm^3}$. "
    "(b) Two precautions: the solid must be completely submerged, so that the whole "
    "of its volume displaces water; and there must be no air bubbles trapped against "
    "the solid, because trapped air would add extra displaced volume and give a "
    "too-small density."
)
NEW_FS["EXAM-P02-02-2"] = (
    "(a) When the solid goes into the water, it pushes aside a volume of water equal "
    "to its own volume, so the rise in the water level reads off the solid's volume "
    "directly: $V=66-42=24\\,\\mathrm{cm^3}$. Density is then mass divided by volume: "
    "$\\rho=43.2\\div24=1.8\\,\\mathrm{g/cm^3}$. "
    "(b) Two things have to be right for that volume reading to be honest. First, "
    "the solid must be completely submerged, because any part sticking out of the "
    "water is a part that is not pushing water aside — so the reading would only "
    "capture a slice of the solid's true volume. Second, there must be no air "
    "bubbles clinging to the solid, because every bubble pushes extra water aside as "
    "well as the solid itself, which makes the solid look bigger than it really is "
    "and gives a density that is too small."
)

# ------------------------- EXAM-P02-03-2 -----------------------------------
OLD_FS["EXAM-P02-03-2"] = (
    "(a) Density = mass ÷ volume = $212\\div80=2.65\\,\\mathrm{g/cm^3}$. Converting "
    "to SI units, $1\\,\\mathrm{g/cm^3}=1000\\,\\mathrm{kg/m^3}$, so "
    "$\\rho_{\\text{rock}}=2.65\\times1000=2650\\,\\mathrm{kg/m^3}$. "
    "(b) Comparing densities in the same units: "
    "$\\rho_{\\text{rock}}=2650\\,\\mathrm{kg/m^3}$ and "
    "$\\rho_{\\text{water}}=1030\\,\\mathrm{kg/m^3}$. Since $2650>1030$, the rock is "
    "denser than sea water, so the rock sinks."
)
NEW_FS["EXAM-P02-03-2"] = (
    "(a) Density is mass divided by volume, and the sample's mass and volume are both "
    "given in matching units, so I can go straight in: "
    "$\\rho=212\\div80=2.65\\,\\mathrm{g/cm^3}$. The sea water's density is in "
    "$\\mathrm{kg/m^3}$, and I can only compare two densities if they are in the "
    "same units — so I convert the rock's value. One gram per cubic centimetre is "
    "the same as a thousand kilograms per cubic metre "
    "($1\\,\\mathrm{g/cm^3}=1000\\,\\mathrm{kg/m^3}$), so "
    "$\\rho_{\\text{rock}}=2.65\\times1000=2650\\,\\mathrm{kg/m^3}$. "
    "(b) Now both densities are in $\\mathrm{kg/m^3}$ and the comparison is fair: "
    "$\\rho_{\\text{rock}}=2650\\,\\mathrm{kg/m^3}$ against "
    "$\\rho_{\\text{water}}=1030\\,\\mathrm{kg/m^3}$. Since $2650>1030$, the rock is "
    "denser than the sea water. A denser object placed in a less dense fluid sinks "
    "(it cannot displace enough fluid to support its own weight), so the rock sinks."
)

# ------------------------- EXAM-P03-02-1 -----------------------------------
OLD_FS["EXAM-P03-02-1"] = (
    "Rearranging $F=ma$ gives $a=F/m$. Substituting the values, "
    "$a=4.0\\div0.20=20\\,\\mathrm{m\\,s^{-2}}$. "
    "Check: $0.20\\times20=4.0\\,\\mathrm{N}$."
)
NEW_FS["EXAM-P03-02-1"] = (
    "The resultant force on the ball and its mass are given, and the question wants "
    "the acceleration — exactly the combination Newton's second law handles. Starting "
    "from $F=ma$ and dividing both sides by $m$ gives $a=F/m$, which is the form I "
    "need. Substituting the values, "
    "$a=4.0\\div0.20=20\\,\\mathrm{m\\,s^{-2}}$. A quick check: if an object of "
    "mass $0.20\\,\\mathrm{kg}$ is accelerating at $20\\,\\mathrm{m\\,s^{-2}}$, the "
    "force needed is $m\\times a=0.20\\times20=4.0\\,\\mathrm{N}$, which agrees with "
    "the force stated in the question."
)

# ------------------------- EXAM-P03-02-2 -----------------------------------
OLD_FS["EXAM-P03-02-2"] = (
    "(a) Rearranging $F=ma$ gives $m=F/a$. Substituting the values, "
    "$m=750\\div2.5=300\\,\\mathrm{kg}$. "
    "(b) The acceleration always points in the same direction as the resultant "
    "force. If the resultant force acted directly opposite to the object's current "
    "direction of travel, the acceleration would also point in that opposite "
    "direction — that is, backwards — and the object would slow down. "
    "Check for (a): $300\\times2.5=750\\,\\mathrm{N}$."
)
NEW_FS["EXAM-P03-02-2"] = (
    "(a) The force and the acceleration are given, and the mass is wanted — so I use "
    "Newton's second law, $F=ma$, and rearrange it to put the mass by itself: "
    "$m=F/a$. Substituting the numbers, "
    "$m=750\\div2.5=300\\,\\mathrm{kg}$. "
    "(b) The direction of acceleration always matches the direction of the resultant "
    "force, because the resultant force is what causes the acceleration in the first "
    "place. If the resultant force switched to act straight against the object's "
    "current direction of travel, the acceleration would swing round with it and "
    "point backwards too — pulling the object back and making it slow down rather "
    "than speed up. "
    "Check for (a): if the mass is $300\\,\\mathrm{kg}$ and it accelerates at "
    "$2.5\\,\\mathrm{m\\,s^{-2}}$, the resultant force must be "
    "$300\\times2.5=750\\,\\mathrm{N}$, which is what the question gave."
)

# ------------------------- EXAM-P03-03-1 -----------------------------------
OLD_FS["EXAM-P03-03-1"] = (
    "(a) Extension = loaded length − unloaded length = $230-200=30\\,\\mathrm{mm}$. "
    "Converting to metres, $30\\,\\mathrm{mm}=0.030\\,\\mathrm{m}$. "
    "(b) The spring constant is $k=F/x=9.0\\div0.030=300\\,\\mathrm{N/m}$. "
    "(c) One valid precaution is to read the length with the eye level with the "
    "scale mark to avoid parallax error — equivalently, use a sight line or a set "
    "square to ensure the measurement is taken perpendicular to the scale. "
    "Check for (b): $300\\times0.030=9.0\\,\\mathrm{N}$."
)
NEW_FS["EXAM-P03-03-1"] = (
    "(a) Extension is how much the spring has stretched beyond its natural length, "
    "which is the loaded length minus the unloaded length — not the loaded length "
    "itself. Here that is $230-200=30\\,\\mathrm{mm}$. The spring constant is "
    "normally quoted in $\\mathrm{N/m}$, so I convert the extension to metres as "
    "well: $30\\,\\mathrm{mm}=0.030\\,\\mathrm{m}$. "
    "(b) The spring constant comes straight out of Hooke's law, $F=kx$. Rearranging "
    "as $k=F/x$ and putting the numbers in: "
    "$k=9.0\\div0.030=300\\,\\mathrm{N/m}$. In words, this spring needs "
    "$300\\,\\mathrm{N}$ of force for every metre of extension. "
    "(c) The commonest reading error on a scale is parallax — looking at the mark "
    "from above or below the level of the pointer makes the reading shift. So the "
    "student should make sure their eye is level with the mark when they take each "
    "measurement, perhaps using a set square against the scale as a sight guide to "
    "keep the view perpendicular. "
    "Check for (b): $k\\times x=300\\times0.030=9.0\\,\\mathrm{N}$, which recovers "
    "the load that was applied."
)

# ------------------------- EXAM-P03-04-1 -----------------------------------
OLD_FS["EXAM-P03-04-1"] = (
    "(a) Moment = force × perpendicular distance from the pivot "
    "$=9.0\\times0.60=5.4\\,\\mathrm{N\\,m}$. "
    "(b) For the beam to balance, the clockwise and anticlockwise moments about the "
    "pivot must be equal, so the other side's moment must also equal "
    "$5.4\\,\\mathrm{N\\,m}$. Rearranging moment = force × distance to find the "
    "unknown force: $F=5.4\\div0.90=6.0\\,\\mathrm{N}$. "
    "Check for (b): $6.0\\times0.90=5.4\\,\\mathrm{N\\,m}$."
)
NEW_FS["EXAM-P03-04-1"] = (
    "(a) The moment of a force about a pivot is just the force times its "
    "perpendicular distance from the pivot, so the $9.0\\,\\mathrm{N}$ force sitting "
    "$0.60\\,\\mathrm{m}$ from the pivot creates a moment of "
    "$9.0\\times0.60=5.4\\,\\mathrm{N\\,m}$. "
    "(b) For the beam to balance, the principle of moments says the clockwise and "
    "anticlockwise moments about the pivot have to be equal. The side I just worked "
    "out gives $5.4\\,\\mathrm{N\\,m}$, so the other side has to provide the same "
    "$5.4\\,\\mathrm{N\\,m}$ to cancel it. That moment comes from the unknown force "
    "$F$ acting at $0.90\\,\\mathrm{m}$ from the pivot. Working the moment equation "
    "backwards, $F=5.4\\div0.90=6.0\\,\\mathrm{N}$. The unknown force sits further "
    "from the pivot than the given one ($0.90\\,\\mathrm{m}$ vs $0.60\\,\\mathrm{m}$), "
    "so it does not have to be as big to make the same turning effect — which is the "
    "classic see-saw trade-off between force and distance. "
    "Check for (b): $6.0\\times0.90=5.4\\,\\mathrm{N\\,m}$, matching the moment on "
    "the other side."
)

# ------------------------- EXAM-P03-04-2 -----------------------------------
OLD_FS["EXAM-P03-04-2"] = (
    "(a) Moment of the $20\\,\\mathrm{N}$ force "
    "$=20\\times0.15=3.0\\,\\mathrm{N\\,m}$. "
    "(b) For balance, the moment on the second side must also equal "
    "$3.0\\,\\mathrm{N\\,m}$. Rearranging moment = force × distance, "
    "$d=3.0\\div12=0.25\\,\\mathrm{m}$. "
    "Check for (b): $12\\times0.25=3.0\\,\\mathrm{N\\,m}$."
)
NEW_FS["EXAM-P03-04-2"] = (
    "(a) The moment of a force about a pivot is force times perpendicular distance, "
    "so the $20\\,\\mathrm{N}$ force acting $0.15\\,\\mathrm{m}$ from the pivot makes "
    "a moment of $20\\times0.15=3.0\\,\\mathrm{N\\,m}$. "
    "(b) For the beam to balance, the other side has to produce an equal and "
    "opposite moment — also $3.0\\,\\mathrm{N\\,m}$. That moment on the second side "
    "comes from the $12\\,\\mathrm{N}$ force acting at an unknown distance $d$. "
    "Running moment $=$ force $\\times$ distance backwards to solve for the distance: "
    "$d=3.0\\div12=0.25\\,\\mathrm{m}$. The $12\\,\\mathrm{N}$ force is smaller than "
    "the $20\\,\\mathrm{N}$ force, so for them to produce the same moment, the "
    "smaller force needs to sit further from the pivot — and the answer, "
    "$0.25\\,\\mathrm{m}$, is indeed further out than the first side's "
    "$0.15\\,\\mathrm{m}$. "
    "Check for (b): $12\\times0.25=3.0\\,\\mathrm{N\\,m}$, which matches the "
    "left-side moment."
)


BUNDLES_AND_IDS = [
    ("bundles/gcse_ciencias_phys__U01_Measurement_and_Motion.json", [
        "EXAM-MOTION-02-1", "EXAM-MOTION-03-1", "EXAM-MOTION-03-2",
        "EXAM-MOTION-03-3", "EXAM-MOTION-04-1", "EXAM-MOTION-04-3",
        "EXAM-MOTION-05-1",
    ]),
    ("bundles/gcse_ciencias_phys__U02_Mass_Weight_and_Density.json", [
        "EXAM-P02-01-1", "EXAM-P02-02-2", "EXAM-P02-03-2",
    ]),
    ("bundles/gcse_ciencias_phys__U03_Forces_and_Pressure.json", [
        "EXAM-P03-02-1", "EXAM-P03-02-2", "EXAM-P03-03-1",
        "EXAM-P03-04-1", "EXAM-P03-04-2",
    ]),
]


def main():
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    applied = {}
    skipped = []
    for b_rel, ids in BUNDLES_AND_IDS:
        b_path = os.path.join(ROOT, b_rel)
        bak = b_path + f".bak_narrate_{stamp}"
        if not os.path.exists(bak):
            shutil.copyfile(b_path, bak)
        bundle = json.load(open(b_path))
        for lk, lesson in bundle.items():
            if not isinstance(lesson, dict):
                continue
            for q in lesson.get("exam_questions") or []:
                qid = q.get("id")
                if qid not in ids:
                    continue
                current = q.get("full_solution", "")
                expected = OLD_FS.get(qid)
                if current != expected:
                    skipped.append((qid, "FS actual no coincide con el escrito previamente — alguien editó"))
                    continue
                q["full_solution"] = NEW_FS[qid]
                applied[qid] = (len(current), len(NEW_FS[qid]))
        with open(b_path, "wb") as f:
            f.write(json.dumps(bundle, ensure_ascii=False, indent=2).encode("utf-8"))
        print(f"[{b_rel}] backup: {os.path.basename(bak)}")

    print(f"\n=== Resumen ===")
    print(f"  Re-narrados: {len(applied)}")
    for qid, (old, new) in sorted(applied.items()):
        print(f"    {qid}: {old} -> {new} chars")
    if skipped:
        print(f"\n  SALTADOS: {len(skipped)}")
        for qid, reason in skipped:
            print(f"    {qid}: {reason}")


if __name__ == "__main__":
    main()
