# Cleaning Data

A single UK retailer’s invoice ledger mixes merchandise, credits and accounting adjustments. Finance needs the signed history. Marketing needs identifiable purchases. Cleaning the common ledger first makes both views reproducible.

## Source and decisions

Daqing Chen (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The compressed cleaned CSV is an adaptation under CC BY 4.0. Changes include converting identifiers to strings, normalising description case and whitespace, and removing identical normalized rows. Anonymous IDs remain missing. Returns and flagged wholesale quantities remain visible. Identical invoice rows might represent real repeated entries because the source lacks line IDs.

## Results and checks

541,909 source rows became 536,641 after removing 5,268 repeated rows. All eight columns met the target types. 136,491 missing cells remained under the documented policy. Review outliers with the retailer before imposing quantity caps. Obtain a source line ID to distinguish repeat scans from duplicate records.

## Run

Follow the [root setup](../README.md). Run analysis.ipynb in this folder. The final cell reads outputs/cleaned_ledger.csv.gz back into pandas and compares every value with the in-memory ledger. outputs/quality.csv and outputs/iqr_review.csv record the before/after measures and thresholds.
