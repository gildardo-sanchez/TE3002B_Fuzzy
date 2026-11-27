"""A06 — A Mamdani inference engine from scratch (STARTER).

Data structures
  crisp_inputs : {'Distance': 1.6, 'Heading': 20}
  input_mfs    : {'Distance': {'near': f, 'medium': g, ...}, ...}  (f(x) -> degree, any callable)
  rules        : [{'if': [('Distance', 'far'), ('Heading', 'small')], 'op': 'and', 'then': 'fast'}, ...]
  y            : output universe (NumPy array)
  output_mfs   : {'fast': array over y, ...}
Run:  pytest tests/test_a06.py -v
"""
import numpy as np


def fuzzify(crisp_inputs, input_mfs):
    """Return {var: {term: degree}} for every input variable and term."""
    raise NotImplementedError  # TODO


def rule_strength(degrees, antecedents, op="and"):
    """Firing strength of one rule: min of the antecedent degrees for 'and', max for 'or'."""
    raise NotImplementedError  # TODO


def mamdani(crisp_inputs, input_mfs, rules, y, output_mfs, defuzz="centroid", output_peaks=None,
            implication="min"):
    """Full Mamdani pipeline: fuzzify -> rule strengths -> implication (clip with min, or scale with 'prod')
    -> aggregation (max) -> defuzzification.
    defuzz: 'centroid' | 'mom' | 'com' (center of maxima: weighted mean of output_peaks[term] using, for each
    output term, the largest strength of the rules that conclude it).
    Return (crisp_output, aggregated_mu, list_of_rule_strengths)."""
    raise NotImplementedError  # TODO


def control_surface(f, xs, ys):
    """Evaluate a 2-input controller f(x, y) on a grid; return Z with Z[j, i] = f(xs[i], ys[j])."""
    raise NotImplementedError  # TODO
