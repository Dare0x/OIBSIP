# EDA on Retail Sales Data

The unit of observation is one recorded purchase line. The business question is whether a rise in purchase value reflects more active buyers, higher spending per buyer, or a change in product mix.

## Source and scope

Berke et al., Open e-commerce 1.0, Harvard Dataverse, CC0 1.0. [Dataset](https://doi.org/10.7910/DVN/YGLYDY). The source has 1,850,717 purchase rows. To compare like periods, the analysis selects the four complete calendar years 2018–2021. Survey responses are linked by an anonymous ID. We count 4,991 unique active respondents and 1,368,563 eligible lines. Product codes support item-level rankings. Age bands and gender come directly from the survey. The panel is voluntary. Spending includes stored value and is a proxy for gross sales.

## Results

Recorded purchase value totalled $32,398,824.39. Q4 led in each year. The biggest individual code by quantity was a gift-card reload. Separate stored value before making inventory decisions. Missing categories represented $2.17 million, more than any named category. Prioritise catalogue repair by value.

## Run and check

Follow the [root setup](../README.md), then run analysis.ipynb from this directory. The notebook checks eligible buyer IDs and reconciles monthly, quarterly and category totals. Compare outputs/monthly.csv with outputs/buyer_activity.csv to explain the November–December 2021 difference. Eight figures and their supporting CSVs are in outputs/.
