# Music & Focus: The Effects of Background Music on Working Memory and Mood  
**COGS 108: Data Science in Practice**

## Project Overview
This project investigates how different background music conditions affect **working memory performance** and **emotional and focus states**. Using experimental data collected from participants exposed to various music genres (Pop, Rap, EDM, Classical) and Silence, we analyze task accuracy and self-reported mood measures to understand whether music type significantly influences cognitive focus.

Our goal is to apply the full **data science process** from question formation and ethical considerations to statistical analysis and interpretation.

## Research Questions
1. Does background music genre significantly affect **working memory performance**?
2. Are **instrumental music genres** associated with better task performance than lyrical music?
3. Does background music influence **mood**, as measured by PANAS scores?
4. How do individual differences and experimental limitations shape our conclusions?


## Hypotheses
- Instrumental music (Classical, EDM) will lead to **higher task accuracy** than lyrical music (Pop, Rap).
- Silence will fall between instrumental and lyrical conditions.
- Mood effects will vary by genre, with music generally increasing positive affect compared to silence.

## 📂 Dataset Description
The dataset includes:
- **Digit span task performance** (number correct)
- **Music condition** (Pop, Rap, EDM, Classical, Silence)
- **PANAS scores** (Positive Affect, Negative Affect)
- **Participant-level metadata** (when applicable)

Data were cleaned, merged, and analyzed using Python.


## Methods & Analysis
### Exploratory Data Analysis (EDA)
- Distribution plots and summary statistics by music condition
- Identification of variance differences and potential confounds

### Statistical Tests
- **One-way ANOVA** to test differences in working memory performance across music conditions
- **One-way ANOVA** for PANAS scores
- Post-hoc comparisons where appropriate
- Effect size interpretation to contextualize statistical significance

## Deployment & Reproducibility
- All analysis code and figures are version-controlled on GitHub.
- The project can be rerun end-to-end using the provided notebooks/scripts.
- If issues arise, prior versions can be restored using Git history.

## Key Findings (Summary)
- Music genre showed **modest differences** in working memory performance.
- Instrumental music tended to perform slightly better on average, but effects were not uniformly strong.
- Mood effects varied and did not always align with performance outcomes.
- Results highlight how **context, variability, and experimental design** shape interpretations in data science.
- 

## Limitations & Future Work
- Small and uneven sample sizes across conditions
- Short task duration may not reflect real-world focus
- Future studies could include:
  - Larger, more diverse samples
  - Longitudinal focus tasks
  - Personal music preference as a covariate

## Technologies Used
- Python (Pandas, NumPy, SciPy, Matplotlib, Seaborn)
- Jupyter Notebooks
- Git/GitHub


## Acknowledgements
This project was completed as part of **COGS 108: Data Science in Practice** at UC San Diego.  
