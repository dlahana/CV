# Astera Residency — short-answer drafts (Dean Lahana)

Working drafts. Character counts are measured against the stated limits in a
script below; anything over is flagged. Each answer has a **draft** (submit this)
and, where useful, **notes / alternates**.

Tension to resolve up front: Astera leans hard on **open science**, and your Q10
instinct is to hold results back for a possible company. I've written Q8 and Q10
to be honest about that rather than paper over it — defaulting to open on the
foundational work, and asking for delayed disclosure only on specific product-ready
sequences. That reads as mature, not evasive. Flag if you'd rather go more or less open.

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
In scope: the computational biophysics. Caseins are intrinsically disordered proteins (IDPs) — a class that defeats standard structural modeling yet underlies much of human biology and is a central bottleneck in recombinant-protein production. Building reusable models of casein conformational ensembles, their calcium-phosphate-driven self-assembly, and the design of phosphomimetic analogues is a life-sciences methods problem whose reach extends well beyond dairy.

Out of scope: the food-tech end. I won't run a creamery, do sensory panels, formulate consumer products, or scale fermentation. Wet-lab expression and functional validation happen through collaborators, not in-house. "Vegan cheese" is the motivating application and the source of concrete, falsifiable targets — does an analogue micellize, bind calcium, gel with rennet? — but the residency's output is the model, the method, and the design rules, not a product.
Q4>>>

---

## Q5 — Why is this problem important? (≤1000 chars)

<<<Q5
Dairy is among the most resource- and emissions-intensive foods per calorie, and it carries severe animal-welfare costs: lactation is sustained by repeated insemination, and culled dairy cows are frequently lame or injured. Shifting diets is one of the highest-leverage ways individuals can cut their footprint — but it stalls on cheese. Of every plant-based category, cheese has the lowest consumer satisfaction relative to its animal version, because no plant formulation reproduces casein's material behavior: the melt, stretch, and crumble that make cheese cheese. So cheese is a disproportionate blocker to plant-based adoption — people who happily switch their milk or their burger still won't give up cheese. Solving it at the molecular level, authentic casein without the cow, removes that blocker. And it does so while advancing how we model and engineer intrinsically disordered proteins, a problem that matters far beyond food.
Q5>>>

---

## Q6 — Why you? What progress? (≤1000 chars)

<<<Q6
I'm a computational chemist (Ph.D., Stanford, Todd Martínez group) who does exactly what this needs: building molecular-simulation pipelines for hard systems and closing the loop with experiment. My work spans atomistic dynamics, electronic-structure theory, machine-learned surrogate models, and automated screening loops — including the "non-adiabatic nanoreactor," a method for computationally discovering reaction pathways that is structurally the same generate–score–select loop this project needs. I run these at scale (I co-managed a 300-GPU cluster).

Progress: I wrote a full research proposal on this problem, working out the casein-micelle mechanism and a concrete screening strategy for recombinant casein analogues — phosphomimetic mutations with signal-peptide and codon optimization under an evolutionary search. I also bring real commitment to the mission: [PLANT-BASED CREDENTIALS — Food Policy Pathways, coursework, advocacy; fill in].
Q6>>>

Notes: the bracket is the one thing I need from you — send the specifics and I'll
slot them in and recount.

---

## Q7 — Who uses the outputs, and how? (≤1000 chars)

<<<Q7
Two audiences. First, the intrinsically-disordered-protein and biomolecular-condensate community: casein is a tractable, non-pathological, calcium-responsive IDP assembly, which makes it an excellent benchmark system. Open conformational ensembles, force-field and coarse-grained parameters, calcium-binding free energies, and phosphomimetic design rules would be directly reusable by people modeling disordered proteins in disease and by anyone engineering IDPs for recombinant expression. Second, the alternative-dairy and precision-fermentation sector: groups producing recombinant milk proteins could use the designed analogues and the expression-friendliness scoring to choose candidates worth taking into the bioreactor, saving expensive wet-lab cycles. And the natural end state is translation — a venture (possibly one I start) that turns validated casein analogues into real animal-free milk and cheese.
Q7>>>

---

## Q8 — Why Astera? Why not academia/government/industry? (≤1000 chars)

<<<Q8
This project is orphaned by the usual funders in exactly the way Astera exists to fix. Government food and ag research funding is small and has shown no appetite for animal-free dairy at the molecular level. Academia cares about IDPs as a methods problem but has little incentive to chase casein specifically — it reads as "just food," unglamorous for grants and high-profile papers, and it sits awkwardly between biophysics, food science, and protein engineering. Industry has the motivation but not the patience: getting a real handle on casein self-assembly and recombinant-expression design is a multi-year, high-uncertainty effort with no guaranteed product, so companies default to incremental reformulation instead. Astera is the rare place that funds one person to take a foundational, high-upside bet that fits no single field, on a timescale long enough to actually crack it — with an open-science default that makes the methods useful to everyone, not locked inside one firm.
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
Outputs: open conformational-ensemble data for the caseins and their analogues; calcium/phosphate binding free energies; coarse-grained and force-field parameters for casein self-assembly; expression-friendliness scores; and a curated dataset of casein variants across species and conditions with predicted micellization behavior — plus the design methodology itself, the screening loop and the phosphomimetic rules.

Tradeoffs: I'd default to publishing the methods, parameters, and dataset openly. They're most of the scientific value, the most reusable, and what makes the IDP community care. The one place I'd want flexibility is specific lead sequences optimized into a manufacturable product, where immediate open release could hand a competitor a finished design and foreclose the translation path that actually gets better cheese to people. My preference there is delayed disclosure, agreed with Astera up front — not permanent secrecy.
Q10>>>
