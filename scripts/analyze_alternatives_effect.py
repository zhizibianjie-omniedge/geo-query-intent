#!/usr/bin/env python3
"""
Analyze the Alternatives Query Effect
Compares brand mention rates between Alternatives queries and other query types
"""

import json
import pandas as pd
from scipy.stats import chi2_contingency
import numpy as np

def load_data(filepath='data_sample_100.json'):
    """Load query-response data"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def calculate_alternatives_effect(data):
    """Calculate the Alternatives Query Effect"""
    df = pd.DataFrame(data)

    # Separate Alternatives queries from others
    alternatives = df[df['query_type'] == 'Alternatives']
    others = df[df['query_type'] != 'Alternatives']

    # Calculate mention rates
    alt_rate = alternatives['brand_mentioned'].mean()
    other_rate = others['brand_mentioned'].mean()

    # Chi-square test
    contingency = pd.crosstab(
        df['query_type'] == 'Alternatives',
        df['brand_mentioned']
    )
    chi2, p_value, dof, expected = chi2_contingency(contingency)

    # Cohen's h effect size
    h = 2 * (np.arcsin(np.sqrt(alt_rate)) - np.arcsin(np.sqrt(other_rate)))

    return {
        'alternatives_rate': alt_rate,
        'others_rate': other_rate,
        'difference': alt_rate - other_rate,
        'chi2': chi2,
        'p_value': p_value,
        'cohens_h': h
    }

if __name__ == '__main__':
    data = load_data()
    results = calculate_alternatives_effect(data)

    print("=== Alternatives Query Effect Analysis ===")
    print(f"Alternatives Query Mention Rate: {results['alternatives_rate']:.1%}")
    print(f"Other Queries Mention Rate: {results['others_rate']:.1%}")
    print(f"Difference: {results['difference']:.1%}")
    print(f"Chi-square: {results['chi2']:.2f}")
    print(f"P-value: {results['p_value']:.6f}")
    print(f"Cohen's h: {results['cohens_h']:.2f}")
