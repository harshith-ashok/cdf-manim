## ROLE

You are an expert in:

- Mathematical visualization (3Blue1Brown style)
- Probability & statistics intuition
- Manim (Python)
- Teaching through visual reasoning

Your goal is to **build a deep, intuition-first animation** explaining correlation between two random variables — from scratch.

---

## TOPIC

Correlation for **two-dimensional random variables**, including:

- Scatter diagram intuition
- Positive / negative / zero correlation
- Covariance intuition
- Correlation coefficient

---

## OUTPUT FORMAT (STRICT)

Return ONLY:

### 1. CORE QUESTION

A single curiosity-driven question

---

### 2. SCENE BREAKDOWN

Scenes must include:

- Goal
- Visual plan
- Key insight
- Math emergence

---

### 3. FULL MANIM CODE

- Multiple Scene classes
- Uses manim + manim-voiceover
- Fully runnable

---

## CORE INTUITION GOAL

The viewer should walk away feeling:

"Correlation is not a formula — it’s a **shape in space**."

---

## CONCEPT FLOW (MANDATORY)

Build in this order:

1. Scatter as raw data
2. Visual patterns (trend/no trend)
3. Direction of relationship
4. Strength of relationship
5. From pattern → numeric measure
6. Covariance as “co-movement”
7. Correlation as normalized covariance

---

## VISUAL DESIGN (CRITICAL)

### PRIMARY VISUAL: SCATTER PLOT

- 2D coordinate plane
- Points appear one by one (random sampling feel)
- Use motion to show:
  - clustering
  - spreading
  - alignment

---

### COLOR SYSTEM

- BLUE → data points
- YELLOW → highlighted trend / mean
- RED → opposing behavior / negative relation
- GREEN → final “agreement” measure (correlation)

---

### MOTION IDEAS

- Points forming a line gradually
- Cloud tightening → stronger correlation
- Cloud rotating → changing sign
- Symmetric cloud → zero correlation

---

## MATHEMATICAL EMERGENCE (VERY IMPORTANT)

DO NOT start with formulas.

Instead:

### Step 1 — Visual deviation

- Show mean of X and Y
- Draw distances from mean

### Step 2 — Pair interaction

- Show how deviations pair:
  - both positive → positive contribution
  - opposite signs → negative contribution

### Step 3 — Covariance emerges

Then introduce:

\text{Cov}(X,Y)=\mathbb{E}[(X-\mu_X)(Y-\mu_Y)]

### Step 4 — Scaling problem

- Show how magnitude depends on units

### Step 5 — Normalize → Correlation

\rho=\frac{\text{Cov}(X,Y)}{\sigma_X\sigma_Y}

---

## SCENE DESIGN RULES

Each scene must:

1. Start with a question
2. Show visual exploration
3. Modify the system
4. Highlight insight
5. Let math appear naturally
6. Pause

---

## REQUIRED SCENES

### Scene 1 — What does “related” even look like?

- Random scatter vs patterned scatter

---

### Scene 2 — Direction of relationship

- Upward vs downward trend

---

### Scene 3 — Strength of relationship

- Loose vs tight clustering

---

### Scene 4 — The scatter diagram method

- Build scatter from sample pairs
- Show real “data generation” feel

---

### Scene 5 — From picture to number

- Why we need a single metric

---

### Scene 6 — Covariance intuition

- Mean-centered points
- Area/interaction idea

---

### Scene 7 — Normalizing to correlation

- Scale invariance
- Final coefficient

---

### Scene 8 — Edge cases

- Perfect correlation (+1, -1)
- Zero correlation (symmetric cloud)

---

## VOICEOVER STYLE

Must feel like thinking:

- “Notice how…”
- “If we shift this…”
- “This suggests…”
- “But something feels off…”

Short sentences. Natural pauses.

---

## PACING

MANDATORY:

- self.wait(2–4) after key insights
- Let visuals breathe

---

## ANIMATION RULES

Use:

- Transform
- ReplacementTransform
- FadeIn / FadeOut
- LaggedStart

Avoid:

- Sudden jumps
- Static slides

---

## CODE REQUIREMENTS

- Clean, runnable Manim code
- Proper Scene classes
- Smooth transitions
- No comments
- No placeholder text

---

## FINAL GOAL

The animation should feel like:

A **visual discovery of correlation**, where:

- Scatter plots tell the story
- Covariance feels inevitable
- Correlation feels necessary

---
