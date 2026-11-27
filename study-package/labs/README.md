# Labs — TE3002B Module 3 (Intelligent Control)

One Python file per assignment (`a01_*.py` … `a10_*.py`). Fill in the functions marked `TODO`
and check your work with the self-tests:

```bash
pip install -r requirements.txt
pytest tests/test_a01.py -v        # one assignment
pytest -v                          # everything
```

- The tests check **correctness**, not style or the report. Passing all tests is necessary but not sufficient
  for full marks (see the rubric of each assignment).
- Do not edit the files in `tests/`, `belt_sim.py` or `data/`.
- From A06 on you may use your own A01 functions or `scikit-fuzzy` to build membership functions; the
  engine itself (fuzzification, inference, defuzzification) must be your code.
- Work individually or in pairs (see each assignment). Pairs submit once, with both names in the header.
