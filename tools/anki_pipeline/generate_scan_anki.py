import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

STUDENT_NAME = "aathira"
TOPIC_SLUG = "module13_mixtures_solutions"
RUN_STAMP = datetime.now().strftime("%Y_%m_%d_%H%M")
BASE_FILENAME = f"{TOPIC_SLUG}_{STUDENT_NAME}_{RUN_STAMP}.csv"


def next_available_output(base_name):
    candidate = Path("anki") / base_name
    if not candidate.exists():
        return str(candidate)

    stem = candidate.stem
    suffix = candidate.suffix
    n = 2
    while True:
        numbered = candidate.with_name(f"{stem}_{n}{suffix}")
        if not numbered.exists():
            return str(numbered)
        n += 1


OUT = next_available_output(BASE_FILENAME)
DECK = f"Aathira::{TOPIC_SLUG.replace('_', ' ').title().replace(' ', '_')}::{RUN_STAMP}"
STUDENT = "student:aathira"
DOMAIN = "domain:chem"

cards = []


def add(front, back, diff, ctype, skill, topic=None):
    tags = [
        STUDENT,
        DOMAIN,
        f"skill:{skill}",
        f"ctype:{ctype}",
        f"diff:{diff}",
    ]
    if topic:
        tags.append(f"topic:{topic}")
    cards.append((front, back, " ".join(tags), DECK))


# diff:1 (24)
add("What is a heterogeneous mixture?", "A mixture in which the composition is not uniform throughout the sample.", 1, "def", "remember", "heterogeneous-mixture")
add("What are the two major types of heterogeneous mixtures discussed in Lesson 1?", "Suspensions and colloids.", 1, "def", "remember", "heterogeneous-mixture")
add("What is a suspension?", "A heterogeneous mixture with particles that can settle out over time and can be separated by filtration.", 1, "def", "remember", "suspension")
add("What is a colloid?", "A mixture whose dispersed particles stay suspended and do not settle out under normal conditions.", 1, "def", "remember", "colloid")
add("What is Brownian motion?", "The random, jerky motion of dispersed colloid particles caused by collisions with particles of the dispersion medium.", 1, "concept", "remember", "brownian-motion")
add("What is the Tyndall effect?", "The scattering of light by dispersed particles in a colloid (and also in suspensions), making the light beam visible.", 1, "def", "remember", "tyndall-effect")
add("Do true solutions show the Tyndall effect?", "No. Solutions do not show the Tyndall effect.", 1, "concept", "remember", "solutions")
add("What is a homogeneous mixture?", "A mixture with uniform composition where solute and solvent are not visibly distinguishable.", 1, "def", "remember", "homogeneous-mixture")
add("In the equation percent by mass = (mass of solute / mass of solution) x 100, what is mass of solution?", "Mass of solution = mass of solute + mass of solvent.", 1, "equation", "remember", "percent-by-mass")
add("What is percent by mass?", "The ratio of solute mass to total solution mass, multiplied by 100.", 1, "def", "remember", "percent-by-mass")
add("What is percent by volume?", "The ratio of solute volume to total solution volume, multiplied by 100.", 1, "def", "remember", "percent-by-volume")
add("What is molarity?", "Molarity (M) is moles of solute per liter of solution.", 1, "def", "remember", "molarity")
add("Write the molarity formula.", "M = moles of solute / liters of solution", 1, "equation", "remember", "molarity")
add("What is molality?", "Molality (m) is moles of solute per kilogram of solvent.", 1, "def", "remember", "molality")
add("Write the molality formula.", "m = moles of solute / kilograms of solvent", 1, "equation", "remember", "molality")
add("What is mole fraction?", "The ratio of moles of one component to total moles of all components in the solution.", 1, "def", "remember", "mole-fraction")
add("What is the dilution equation shown in the lesson?", "M1V1 = M2V2", 1, "equation", "remember", "dilution")
add("During dilution, what happens to the moles of solute?", "They stay the same (constant).", 1, "concept", "remember", "dilution")
add("What does miscible mean for liquids?", "Two liquids that dissolve in each other in any proportion.", 1, "def", "remember", "miscible-immiscible")
add("What does immiscible mean for liquids?", "Liquids that may be mixed briefly but separate into layers afterward.", 1, "def", "remember", "miscible-immiscible")
add("What does insoluble mean?", "A substance does not dissolve in the given solvent.", 1, "def", "remember", "solubility")
add("What concentration unit is commonly used in reaction planning for aqueous solutions?", "Molarity, because it tracks amount of solute particles per solution volume.", 1, "concept", "remember", "molarity")
add("In a mole-fraction binary solution, what does Xsolute + Xsolvent equal?", "1.00", 1, "law", "remember", "mole-fraction")
add("What does a 1 molal solution mean?", "There is 1 mole of solute per 1 kilogram of solvent.", 1, "def", "remember", "molality")

# diff:2 (30)
add("Why do colloid particles stay suspended instead of settling quickly?", "Collisions with particles of the dispersion medium cause Brownian motion that helps keep dispersed particles suspended.", 2, "concept", "understand", "brownian-motion")
add("How does filtration behavior distinguish suspensions from colloids?", "Suspensions can typically be separated by filtration, while colloids are not separated as easily by simple filtration.", 2, "comparison", "understand", "suspension-vs-colloid")
add("How can you estimate if an unknown appears to be a colloid using light?", "Shine a light beam through it; visible beam scattering indicates the Tyndall effect, consistent with a colloid.", 2, "proc", "understand", "tyndall-effect")
add("Why can a dilute colloid look similar to a true solution at first glance?", "Because dispersed particles are small enough that the mixture may appear clear even though it still scatters light.", 2, "concept", "understand", "colloid")
add("Why does adding acid to milk destabilize it as a colloid?", "It disrupts electrostatic stabilization so particles clump together and separate into curds and whey.", 2, "concept", "understand", "colloid-destabilization")
add("Why can heating destroy some colloids?", "Higher kinetic energy helps particles overcome stabilizing forces, promoting clumping and settling.", 2, "concept", "understand", "colloid-destabilization")
add("How is percent by mass calculated from given masses?", "Add solute and solvent to get solution mass, then compute (mass solute / mass solution) x 100.", 2, "proc", "understand", "percent-by-mass")
add("In the NaCl example (3.6 g NaCl and 100.0 g water), why is the denominator 103.6 g?", "Because mass of solution equals mass of solute plus mass of solvent: 3.6 g + 100.0 g.", 2, "concept", "understand", "percent-by-mass")
add("How is percent by volume conceptually parallel to percent by mass?", "Replace masses with volumes: use (volume solute / volume solution) x 100.", 2, "comparison", "understand", "percent-by-volume")
add("How do you convert mL of solution to L before using molarity?", "Divide the milliliter value by 1000.", 2, "proc", "understand", "molarity")
add("How do you convert grams of solute to moles in concentration problems?", "Use moles = grams / molar mass.", 2, "proc", "understand", "molarity")
add("Why is molarity useful as a conversion factor?", "It converts between liters of solution and moles of solute in either direction.", 2, "concept", "understand", "molarity")
add("Why can you not make a 1.50 M solution by adding 375 g CuSO4.5H2O to exactly 1 L water?", "Because the solute occupies volume; adding it to 1 L water gives more than 1 L total solution.", 2, "misconception", "understand", "preparing-solutions")
add("What is the correct lab idea for preparing a target molarity solution?", "Dissolve measured solute and then bring the total solution volume to the calibration mark.", 2, "proc", "understand", "preparing-solutions")
add("How is dilution physically performed once V1 is calculated?", "Measure V1 of stock solution, then add solvent until final volume V2 is reached.", 2, "proc", "understand", "dilution")
add("Why does concentration decrease when solvent is added during dilution?", "The same moles of solute are spread through a larger total volume.", 2, "concept", "understand", "dilution")
add("When should concentration be expressed as molality instead of molarity?", "When concentration relative to solvent mass is needed, using moles per kilogram of solvent.", 2, "comparison", "understand", "molality")
add("How do you convert solvent grams to kilograms in molality calculations?", "Multiply grams by 1 kg/1000 g (or divide grams by 1000).", 2, "proc", "understand", "molality")
add("In the NaCl molality example, what are the two major computational stages?", "First convert NaCl mass to moles, then divide by kilograms of water.", 2, "proc", "understand", "molality")
add("What does mole fraction represent conceptually?", "Each component's mole share of the total moles in the solution.", 2, "concept", "understand", "mole-fraction")
add("How do mole fractions relate to percent-style interpretation?", "A mole fraction like 0.78 can be interpreted as 78% on a mole basis.", 2, "concept", "understand", "mole-fraction")
add("Why must component mole fractions sum to one in a closed solution composition?", "Because each component contributes part of the same total mole count.", 2, "law", "understand", "mole-fraction")
add("What does 'aqueous solution' indicate about the solvent?", "The solvent is water.", 2, "def", "understand", "solutions")
add("How can observed layer separation help classify a liquid pair?", "If they separate after mixing, the liquids are immiscible.", 2, "proc", "understand", "miscible-immiscible")
add("Why does oil-and-vinegar behavior support immiscibility?", "They form temporary mixtures but separate into layers shortly afterward.", 2, "example", "understand", "miscible-immiscible")
add("How does antifreeze illustrate miscibility from the lesson?", "Ethylene glycol and water mix in all proportions, so they are miscible.", 2, "example", "understand", "miscible-immiscible")
add("What does B20 biodiesel mean in percent-by-volume terms?", "20% biodiesel and 80% petroleum diesel by volume.", 2, "example", "understand", "percent-by-volume")
add("Why is stating concentration method important in communication?", "Different methods (mass%, volume%, M, m, mole fraction) can give different numeric values for the same solution.", 2, "concept", "understand", "concentration-methods")
add("How does homogeneous appearance differ from microscopic composition certainty?", "A mixture can look uniform, but tests like light scattering can reveal dispersed particles.", 2, "comparison", "understand", "homogeneous-vs-colloid")
add("Why does percent by mass use total solution mass instead of only solvent mass?", "Because concentration is defined relative to the entire mixture, not just one component.", 2, "concept", "understand", "percent-by-mass")

# diff:3 (30)
add("A sample scatters light but does not show obvious settling over short observation. Is it more likely a solution or colloid? Why?", "More likely a colloid, because light scattering (Tyndall effect) indicates dispersed particles unlike a true solution.", 3, "analyze", "analyze", "tyndall-effect")
add("If two mixtures both look cloudy, what second test from the lesson helps distinguish suspension from colloid?", "Allow standing and/or attempt filtration: suspensions tend to settle and filter out more readily than colloids.", 3, "comparison", "analyze", "suspension-vs-colloid")
add("You need particle amount per liter for reaction stoichiometry. Which concentration unit best matches this need?", "Molarity, because it gives moles of solute per liter of solution.", 3, "concept", "analyze", "molarity")
add("In percent-by-mass problems, what error occurs if you divide by solvent mass only?", "You overestimate concentration because denominator should be total solution mass.", 3, "misconception", "analyze", "percent-by-mass")
add("Why can a concentrated colloid look opaque while a dilute colloid can look clear?", "Both scatter light, but higher particle density in concentrated colloids increases visible cloudiness.", 3, "concept", "analyze", "colloid")
add("A student reports Tyndall effect in a sample and labels it a true solution. Evaluate the claim.", "The claim is inconsistent; true solutions do not exhibit the Tyndall effect.", 3, "misconception", "analyze", "tyndall-effect")
add("You are given grams of solute and mL of solution. What conversion chain is required before computing molarity?", "Convert grams to moles using molar mass, then convert mL to L, then divide moles by liters.", 3, "proc", "analyze", "molarity")
add("How can molarity be rearranged to solve for moles when M and V are known?", "moles of solute = M x liters of solution.", 3, "equation", "analyze", "molarity")
add("How can molarity be rearranged to solve for volume when moles and M are known?", "liters of solution = moles of solute / M", 3, "equation", "analyze", "molarity")
add("A prep plan says 'add solute to 1.00 L water to make 1.00 L solution.' What conceptual issue is present?", "Final volume will exceed 1.00 L because dissolved solute contributes to solution volume.", 3, "misconception", "analyze", "preparing-solutions")
add("When using M1V1 = M2V2, what does V1 represent?", "The volume of the concentrated stock solution taken for dilution.", 3, "def", "analyze", "dilution")
add("When using M1V1 = M2V2, what does V2 represent?", "The final total volume after dilution.", 3, "def", "analyze", "dilution")
add("Why should V1 in a dilution usually be less than V2 when M1 > M2?", "Because a smaller volume of concentrated stock is expanded to a larger diluted volume.", 3, "concept", "analyze", "dilution")
add("In molality calculations, why is using kilograms of solvent critical?", "Molality is defined per kilogram of solvent, so using grams directly gives a value off by a factor of 1000.", 3, "misconception", "analyze", "molality")
add("A solution has Xsolute = 0.22 and Xsolvent = 0.78. What composition check confirms consistency?", "Their sum is 1.00, which is required for mole fractions in a two-component system.", 3, "law", "analyze", "mole-fraction")
add("How does concentration method choice affect comparability of reported values?", "Different methods normalize by different bases (solution mass, volume, solvent mass, total moles), so numbers are not interchangeable without conversion.", 3, "comparison", "analyze", "concentration-methods")
add("Given two labels, 1 M NaOH and 1 m NaOH, are they the same concentration description?", "No. 1 M is per liter of solution; 1 m is per kilogram of solvent.", 3, "comparison", "analyze", "molarity-vs-molality")
add("Why can colloid destabilization be linked to electric interactions in matter?", "Changes like added acid can alter interparticle electrostatic conditions, causing dispersed particles to aggregate.", 3, "concept", "analyze", "colloid-destabilization")
add("In the cheese example, what observation indicates colloid breakdown?", "Milk clumps into curds and separates from liquid whey.", 3, "example", "analyze", "colloid-destabilization")
add("If a sample settles with time and can be filtered, what is the most defensible classification?", "Suspension.", 3, "analyze", "analyze", "suspension")
add("If a sample appears uniform and never scatters a light beam, what is most likely?", "A true solution.", 3, "analyze", "analyze", "solutions")
add("Why is 'looks clear' alone insufficient evidence for classifying a mixture as a solution?", "Dilute colloids can appear clear yet still scatter light.", 3, "misconception", "analyze", "homogeneous-vs-colloid")
add("How does adding solvent change the ratio in concentration expressions?", "It increases denominator terms tied to volume or solution amount, reducing concentration if solute moles stay fixed.", 3, "concept", "analyze", "dilution")
add("What is the analytical difference between mass percent and volume percent inputs?", "Mass percent uses masses of components; volume percent uses component volumes.", 3, "comparison", "analyze", "mass-vs-volume-percent")
add("In concentration reporting, why should units accompany symbols like M or m?", "To avoid ambiguity about whether values are per liter solution or per kilogram solvent.", 3, "concept", "analyze", "concentration-methods")
add("You need to check if two mole fractions are plausible: 0.60 and 0.50. What is the verdict?", "Not plausible for a binary solution because they sum to 1.10, not 1.00.", 3, "analyze", "analyze", "mole-fraction")
add("How does Brownian motion relate to microscopic collisions?", "Random collisions of medium particles with dispersed particles drive erratic motion.", 3, "concept", "analyze", "brownian-motion")
add("If electrolyte addition causes colloid particles to clump, what property has likely been disrupted?", "Electrostatic stabilization between dispersed particles.", 3, "concept", "analyze", "colloid-destabilization")
add("When converting 100.5 mL to liters for molarity, what precision behavior should be preserved?", "Keep significant figures consistent with given data, yielding 0.1005 L here.", 3, "proc", "analyze", "molarity")
add("What does it mean if a concentration method is described as qualitative versus quantitative?", "Qualitative gives descriptive strength only; quantitative gives measurable numeric ratios.", 3, "comparison", "analyze", "concentration-methods")

# diff:4 (24)
add("A solution contains 3.6 g NaCl and 100.0 g water. What is percent by mass of NaCl?", "3.5% by mass, using (3.6 / 103.6) x 100.", 4, "example", "apply", "percent-by-mass")
add("In the NaCl ocean-water-style example, what total solution mass must be used before percent calculation?", "103.6 g total solution.", 4, "proc", "apply", "percent-by-mass")
add("A glucose solution has 5.10 g C6H12O6 in 100.5 mL solution. What molarity is shown in the lesson example?", "0.282 M.", 4, "example", "apply", "molarity")
add("From the glucose example, what intermediate moles of C6H12O6 are used before dividing by liters?", "0.0283 mol C6H12O6.", 4, "proc", "apply", "molarity")
add("From the glucose example, what liter volume corresponds to 100.5 mL solution?", "0.1005 L.", 4, "proc", "apply", "molarity")
add("You need 100 mL of 1.50 M CuSO4.5H2O solution. How much solute mass does the lesson compute?", "37.5 g CuSO4.5H2O.", 4, "example", "apply", "preparing-solutions")
add("For the CuSO4.5H2O preparation section, what mass corresponds to 1.50 mol using 249.70 g/mol?", "About 375 g for 1.50 mol.", 4, "proc", "apply", "preparing-solutions")
add("In dilution Example 3, M1 = 2.00 M, M2 = 0.300 M, V2 = 0.50 L. What V1 is required?", "0.075 L, which is 75 mL.", 4, "example", "apply", "dilution")
add("After computing V1 = 0.075 L in the dilution example, what is the practical lab step?", "Measure 75 mL stock and dilute with water to final volume 0.50 L.", 4, "proc", "apply", "dilution")
add("A student has 4.5 g NaCl in 100.0 g water. What molality does the lesson obtain?", "0.77 mol/kg.", 4, "example", "apply", "molality")
add("In the molality example, what kilograms of solvent are used from 100.0 g H2O?", "0.1000 kg H2O.", 4, "proc", "apply", "molality")
add("In the molality example, what approximate moles of NaCl are used?", "0.077 mol NaCl.", 4, "proc", "apply", "molality")
add("A binary HCl/H2O solution has 36 g HCl and 64 g H2O in the lesson. What mole fraction is reported for HCl?", "X_HCl = 0.22.", 4, "example", "apply", "mole-fraction")
add("For the same HCl/H2O example, what mole fraction is reported for water?", "X_H2O = 0.78.", 4, "example", "apply", "mole-fraction")
add("What quick sum check should you perform on the HCl and H2O mole fractions?", "Verify X_HCl + X_H2O = 1.00.", 4, "proc", "apply", "mole-fraction")
add("A mixture is described as B20 fuel. What composition should you report?", "20% biodiesel and 80% petroleum diesel by volume.", 4, "example", "apply", "percent-by-volume")
add("In a lab note, concentration is listed without method. What correction should be applied first?", "Specify method explicitly (for example mass%, volume%, M, m, or mole fraction).", 4, "proc", "apply", "concentration-methods")
add("If a sample visibly scatters a flashlight beam in class demo, what classification test result does that suggest?", "Positive Tyndall effect, suggesting colloid or suspension rather than true solution.", 4, "graph", "apply", "tyndall-effect")
add("A milk sample is heated and acidified, then clumps appear. What process from the lesson does this model?", "Colloid destabilization leading to aggregation (curd formation) and phase separation.", 4, "example", "apply", "colloid-destabilization")
add("In preparing a standard molar solution, should final volume be set before or after dissolving solute?", "After dissolving, then adjust to calibration mark.", 4, "proc", "apply", "preparing-solutions")
add("A student diluted stock and says moles decreased because concentration decreased. How should this be corrected for standard dilution?", "Moles of solute remain constant; only concentration decreases due to increased volume.", 4, "misconception", "apply", "dilution")
add("If you need to estimate concentration from visual darkness of tea in the lesson figure, what qualitative relationship is implied?", "Darker/stronger appearance corresponds to higher concentration.", 4, "graph", "apply", "qualitative-concentration")
add("Given only mass of solute and mass of solvent, which concentration method can you directly compute first?", "Percent by mass.", 4, "proc", "apply", "percent-by-mass")
add("Given moles of solute and kilograms of solvent, which concentration method is directly computable?", "Molality.", 4, "proc", "apply", "molality")

# diff:5 (12)
add("A student claims: 'If it scatters light, it must be a true solution.' Diagnose the error and fix it.", "Error: true solutions do not scatter light. Tyndall scattering indicates colloid or suspension, not a true solution.", 5, "misconception", "evaluate", "tyndall-effect")
add("A report computes percent by mass as solute mass divided by solvent mass. Why is this wrong?", "Percent by mass requires division by total solution mass (solute + solvent), then multiplying by 100.", 5, "misconception", "evaluate", "percent-by-mass")
add("A dilution calculation uses M1V1 = M2V2 but sets V1 equal to final flask volume. What conceptual mistake is this?", "V1 is stock volume transferred, while final flask volume is V2.", 5, "misconception", "evaluate", "dilution")
add("A student writes 1 M NaOH equals 1 m NaOH. Evaluate this statement.", "Incorrect. 1 M is moles per liter solution; 1 m is moles per kilogram solvent.", 5, "comparison", "evaluate", "molarity-vs-molality")
add("A classmate states that adding solvent changes moles of solute in a closed dilution. Is this valid?", "No. In dilution, moles of solute remain constant; solvent addition changes concentration and volume.", 5, "misconception", "evaluate", "dilution")
add("An analyst forgets to convert mL to L before applying molarity. What systematic effect can this create?", "A 1000-fold scale error in molarity-related calculations.", 5, "misconception", "evaluate", "molarity")
add("Someone computes molality using grams of solvent in the denominator. Why is the result invalid?", "Molality requires kilograms of solvent; using grams inflates the value by a factor of 1000.", 5, "misconception", "evaluate", "molality")
add("A binary solution has reported mole fractions 0.72 and 0.41. Critique the report.", "Invalid for a two-component system because mole fractions must sum to 1.00.", 5, "misconception", "evaluate", "mole-fraction")
add("A prep instruction says 'add 375 g CuSO4.5H2O to 1 L water to make 1.50 M.' Evaluate and correct.", "Incorrect method. Dissolve measured solute and then dilute to final volume of 1 L solution, not 1 L water.", 5, "misconception", "evaluate", "preparing-solutions")
add("A student identifies a sample as colloid only because it looks clear. Why is this criterion weak?", "Appearance alone is insufficient; dilute colloids may look clear, so tests like Tyndall scattering are needed.", 5, "misconception", "evaluate", "homogeneous-vs-colloid")
add("A worksheet says concentration methods are interchangeable labels for one value. Evaluate that claim.", "False. Different methods use different reference quantities, so numeric values differ unless converted properly.", 5, "comparison", "evaluate", "concentration-methods")
add("A learner concludes colloids are always permanent because particles do not settle quickly. What correction fits the lesson?", "Colloid stability can be disrupted by factors like heating or adding acid/electrolyte, causing aggregation.", 5, "misconception", "evaluate", "colloid-destabilization")

# validation
if len(cards) != 120:
    raise ValueError(f"Expected 120 cards, found {len(cards)}")

fronts = [c[0] for c in cards]
if len(fronts) != len(set(fronts)):
    raise ValueError("Duplicate Front values detected")

# Validate difficulty distribution and ordering
counts = Counter()
prev = 0
for _, _, tags, _ in cards:
    diff_tag = [t for t in tags.split() if t.startswith("diff:")][0]
    d = int(diff_tag.split(":")[1])
    if d < prev:
        raise ValueError("Cards are not in non-decreasing difficulty order")
    prev = d
    counts[d] += 1

expected = {1: 24, 2: 30, 3: 30, 4: 24, 5: 12}
if dict(counts) != expected:
    raise ValueError(f"Unexpected diff counts: {dict(counts)}")

for front, back, tags, deck in cards:
    tagset = tags.split()
    required_prefixes = ["student:", "domain:", "skill:", "ctype:", "diff:"]
    for p in required_prefixes:
        if sum(1 for t in tagset if t.startswith(p)) != 1:
            raise ValueError(f"Tag validation failed for card: {front}")
    if deck != DECK:
        raise ValueError("Deck column invalid")

with open(OUT, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, quoting=csv.QUOTE_ALL)
    writer.writerow(["Front", "Back", "Tags", "Deck"])
    writer.writerows(cards)

print(f"Wrote {OUT} with {len(cards)} cards")
