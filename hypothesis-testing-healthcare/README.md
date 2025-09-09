# Hypothesis Testing in Healthcare

## Objective
This project evaluates the safety of a hypothetical pharmaceutical drug using hypothesis testing. 
The main goals are:
1. Test if the adverse reaction rate is significantly higher than a 5% safety threshold.
2. Test if age significantly influences the likelihood of adverse reactions.

## Steps
1. **Data Simulation** – 500 patients with age (18–80) and adverse reaction outcomes (10% rate).
2. **One-sample z-test** – To check if adverse reactions > 5% baseline.
3. **Chi-square test** – To test if age group (<40 vs ≥40) influences adverse events.
4. **Visualization** – Bar plot showing adverse reaction rates by age group.

## Files
- `drug_data.csv` → simulated patient dataset
- `hypothesis_testing.py` → code for analysis
- `adverse_by_age.png` → visualization of results

## Results
- If p < 0.05 in z-test → drug shows significantly higher adverse reactions than safe baseline.
- If p < 0.05 in chi-square test → age significantly influences adverse events.

This project demonstrates how hypothesis testing can support **data-driven drug safety analysis**.
