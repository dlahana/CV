# Astera Residency — short-answer drafts (Dean Lahana)

Working drafts. Character counts are measured against the stated limits in a
script below; anything over is flagged. Each answer has a **draft** (submit this)
and, where useful, **notes / alternates**.

Framing choices baked in (per your notes): **food-first, not a method-development
pitch** — Q4/Q5/Q7/Q8 lead with the cheese/dairy problem and treat the IDP
transferability as a genuine secondary benefit, not the headline. **Lean open** —
Q10 commits to publishing the computational results (micelles, analogues, etc.)
openly, holding back only a specific wet-lab-validated production lead, and only
with a short disclosure delay. The **infant-formula** point is threaded through
Q5/Q7/Q8: recombinant casein is already valued there, which shows the molecular
problem is real and tractable, while vegan cheese is the neglected framing.

---

## Q3 — What you intend to create (≤300 chars, ≤2 sentences)

<<<Q3
I will build a computational model of the casein micelle and its proteins, then use it to design casein analogues that self-assemble without the post-translational modifications that make them hard to make recombinantly — a route to molecularly authentic, animal-free milk, and real cheese from it.
Q3>>>

Notes: one sentence, maximally dense. Alternate framing if you'd rather split it:
"I want to understand the casein micelle at the molecular level. I'll use that
model to design recombinant-friendly casein analogues that enable authentic,
animal-free milk — the basis for every real cheese."

---

## Q4 — In and out of scope (≤1000 chars)

<<<Q4
In scope: the computational science of the casein micelle — modeling how the caseins (intrinsically disordered milk proteins) form the calcium-phosphate-crosslinked assembly behind cheese's melt, stretch, and structure, and using those models to design casein analogues that are easier to produce recombinantly. The honest near-term goal is dairy: molecularly authentic animal-free milk, and the cheese made from it. A genuine secondary benefit is that caseins are a tractable window onto a broader class of disordered, calcium-binding proteins, so the methods and data should transfer.

Out of scope: the downstream food-tech build-out. I won't run a creamery, do sensory panels, formulate finished products, or scale fermentation; wet-lab expression and functional validation go through collaborators. This isn't method development dressed up as food — the modeling is in service of the cheese problem, and the outputs are models, data, and design rules for making casein without a cow.
Q4>>>

---

## Q5 — Why is this problem important? (≤1000 chars)

<<<Q5
Dairy is among the most resource- and emissions-intensive foods per calorie, and it carries severe animal-welfare costs: lactation is sustained by repeated insemination, and culled cows are frequently lame or injured. Shifting diets is one of the highest-leverage ways people can cut their footprint — but it stalls on cheese. Of every plant-based category, cheese has the lowest consumer satisfaction, because no plant formulation reproduces casein's material behavior: the melt, stretch, and crumble that make cheese cheese. So cheese is a disproportionate blocker to plant-based adoption — people who switch their milk or their burger still won't give up cheese. Solving it means making real casein without the cow. The same recombinant caseins are already being pursued for infant formula, which shows the molecular problem is real and tractable — the vegan-cheese framing is simply the part no one is seriously funding.
Q5>>>

---

## Q6 — Why you? What progress? (≤1000 chars)

<<<Q6
I'm a computational chemist (Ph.D., Stanford, Todd Martínez group) who does exactly what this needs: building molecular-simulation pipelines for hard systems and closing the loop with experiment. My work spans atomistic dynamics, electronic-structure theory, machine-learned surrogate models, and automated screening loops — including the "non-adiabatic nanoreactor," which automates discovery of reaction pathways through the same generate–score–select loop this project needs. I run these at scale (I co-managed a 300-GPU cluster).

Progress: I wrote a full research proposal on this problem, working out the casein-micelle mechanism and a screening strategy for recombinant casein analogues — phosphomimetic mutations with signal-peptide and codon optimization under an evolutionary search. My commitment to the mission is long-standing: I've done Food Policy Pathways, the Stanford Alternative Protein Project, and alternative-protein coursework (EA × Cambridge; iCARE food-systems governance).
Q6>>>

---

## Q7 — Who uses the outputs, and how? (≤1000 chars)

<<<Q7
Most directly, the alternative-dairy and precision-fermentation sector: groups producing recombinant milk proteins could use the designed analogues and the expression-friendliness scoring to pick candidates worth taking into the bioreactor, saving costly wet-lab cycles. Recombinant casein is already wanted beyond cheese — infant formula and medical nutrition — so those makers are a natural second user. Third, the intrinsically-disordered-protein community: casein is a tractable, non-pathological, calcium-responsive IDP assembly, so open ensembles, binding free energies, and design rules should transfer to others modeling or engineering disordered proteins. And the natural end state is translation — a venture (possibly one I start) turning validated analogues into real animal-free milk and cheese.
Q7>>>

---

## Q8 — Why Astera? Why not academia/government/industry? (≤1000 chars)

<<<Q8
This project is orphaned by the usual funders in the way Astera exists to fix. Government food and ag research funding is small and has shown no appetite for animal-free dairy at the molecular level. Academia cares about disordered proteins as a methods problem but has little incentive to chase casein specifically — it reads as "just food," unglamorous for grants and high-profile papers, and sits between biophysics, food science, and protein engineering. Industry does want recombinant casein — mostly for infant formula — but that work is proprietary, product-narrow, and not aimed at the open, foundational understanding of casein self-assembly that the cheese problem needs; building that understanding is a multi-year, uncertain effort, so companies default to incremental reformulation. Astera is the rare place that funds one person to take a foundational, high-upside, open bet that fits no single field, on a timescale long enough to actually crack it.
Q8>>>

---

## Q9 — How will you achieve this technically? Steps, tools, resources. (≤1000 chars)

<<<Q9
Caseins are disordered, so there's no single structure to solve — the object is a conformational ensemble. Approach, atomistic to coarse-grained:

1. Ensembles: all-atom MD with IDP-tuned force fields plus enhanced sampling (replica exchange, metadynamics) for single caseins and phosphoserine-cluster peptides; coarse-grained and sequence-based models (Martini, CALVADOS-type) to reach self-assembly length scales.
2. Phosphomimetic comparison: for each analogue (phosphoserine vs. Asp/Glu or non-canonical mimics) compute charge patterning, ensemble dimensions, and — the crux — calcium/phosphate binding free energies, with QM/MM for coordination geometry, scoring how well it reproduces wild-type micellization.
3. Expression-friendliness: aggregation and solubility predictors to flag host problems.
4. Wrap these into a generate–score–select loop with ML surrogates to search sequence space.

Validation via wet-lab collaborators (expression, DLS, gelation). Main resource: GPU compute.
Q9>>>

Notes / fuller version for your own understanding (not for the box):
- **Why ensembles, not structures:** caseins have little stable secondary/tertiary
  structure (β-casein especially, high proline). Any metric has to be an ensemble
  average, so single-structure tools (AlphaFold, one MD trajectory) aren't enough.
- **The three length/accuracy tiers:**
  - *QM / QM-MM* for the local chemistry that phosphomimetics are supposed to
    reproduce: the Ca²⁺–phosphoserine coordination shell. A pSer carries ~–2 charge
    and chelates Ca²⁺ differently than Asp/Glu (~–1). This is where "is Asp a good
    mimic?" is actually decided, and it's squarely your QM wheelhouse (TeraChem/ORCA/Psi4).
  - *All-atom MD + enhanced sampling* (a99SB-disp / CHARMM36m-type IDP force fields;
    REMD/REST2, metadynamics) for single-chain ensembles and phosphopeptide–calcium
    binding free energies (FEP/umbrella sampling/thermodynamic integration).
  - *Coarse-grained / sequence models* (Martini 3; CALVADOS / HPS hydropathy models,
    which are built for IDP dimensions and phase/self-association behavior) for the
    actual micellization — multi-chain assembly with calcium-phosphate surrogates.
- **The metrics / "computational readout" you asked about:** candidate list —
  (a) sequence charge decoration / κ patterning (Das–Pappu), (b) radius of gyration
  and contact maps vs. wild type, (c) Ca²⁺/phosphate binding ΔG, (d) self-association
  propensity in CG multi-chain runs, (e) aggregation/solubility score in the host
  (CamSol/Aggrescan/TANGO-type). Composite "casein-likeness" vs. "expression-friendliness"
  — the two axes your screen optimizes.
- **Start small (matches your proposal's Fig. 3 loop):** one casein or even one
  phosphoserine-cluster peptide; validate the pipeline reproduces a known behavior
  (e.g. wild-type binds calcium and self-associates, dephosphorylated doesn't) before
  scaling to full caseins and cross-species variants.
- **Natural ML angle (plays to your GPR/surrogate work):** the expensive step is the
  binding free energy / assembly sim; a surrogate trained on computed points lets the
  evolutionary search explore sequence space cheaply — the same move as your
  gradient-enhanced GPR geometry-optimization work.

---

## Q10 — Expected outputs + open-publishing tradeoffs (≤1000 chars)

<<<Q10
Outputs: open conformational-ensemble data for the caseins and their analogues; calcium/phosphate binding free energies; coarse-grained and force-field parameters for casein self-assembly; expression-friendliness scores; and a curated dataset of casein variants across species and conditions with predicted micellization behavior — plus the design methodology itself.

On open publishing: I lean open. The computational results — how different caseins, micelles, and analogues behave — are exactly the shareable, reusable core, and I'd plan to publish them alongside the methods, parameters, and dataset. The one thing I'd handle carefully is a specific, wet-lab-validated lead sequence optimized for manufacturing, where I might ask Astera for a short disclosure delay so a translation path stays viable. Everything upstream of that — the science of why a given analogue does or doesn't work — I'd default to releasing openly.
Q10>>>
