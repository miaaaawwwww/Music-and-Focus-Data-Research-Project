# modules/effects.py

import numpy as np
import pandas as pd
from itertools import combinations
from scipy.stats import kruskal


def cohens_d(x, y):
    """Cohen's d for two independent samples."""
    x = np.asarray(x)
    y = np.asarray(y)

    m1, m2 = x.mean(), y.mean()
    sd1, sd2 = x.std(ddof=1), y.std(ddof=1)
    pooled_sd = np.sqrt((sd1**2 + sd2**2) / 2)
    return (m1 - m2) / pooled_sd


def pairwise_cohens_d(df, cond_col, score_col):
    """
    Compute pairwise Cohen's d for all levels of cond_col.
    Returns a DataFrame with Condition 1, Condition 2, d.
    """
    conditions = df[cond_col].unique()
    group_data = {c: df[df[cond_col] == c][score_col] for c in conditions}

    rows = []
    for c1, c2 in combinations(conditions, 2):
        d = cohens_d(group_data[c1], group_data[c2])
        rows.append([c1, c2, round(d, 3)])

    return pd.DataFrame(rows, columns=["Condition 1", "Condition 2", "Cohen's d"])

# AI assistance note:
# The initial versions of these effect-size helper functions (cohens_d, pairwise_cohens_d, eta_squared, epsilon_squared_kruskal
#) were partially generated with ChatGPT (OpenAI, GPT-5.1) in response to my prompts about computing effect sizes in Python. 
# I reviewed and tested all functions, made edits to fit my data.