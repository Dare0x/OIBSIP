# Oasis Infobyte Data Analytics Internship Projects

Three Level 1 studies by Dare Ayodeji, prepared with AI assistance for independent review and reproduction.

| Task | Question | Project |
| --- | --- | --- |
| 1 | Which products and categories drive observed spending? | [Retail sales](DataAnalytics-L1-EDARetailSales/) |
| 3 | Which invoice records can support customer reporting? | [Cleaning data](DataAnalytics-L1-CleaningData/) |
| 2 | How do recent, recurring and high-spending buyers differ? | [Customer segmentation](DataAnalytics-L1-CustomerSegmentation/) |

Install the versions in requirements.txt with Python 3.11 or later, then open each notebook in Jupyter. Run the acquisition script from the repository root before opening a notebook.

## Reproduction order

1. From this directory run `python -m pip install -r requirements.txt`, then `python acquire.py`.
2. Open a notebook from its own project directory in JupyterLab or VS Code with the same Python interpreter. Select Restart Kernel and Run All. The retail panel study runs independently.
3. Run Cleaning Data before Customer Segmentation to regenerate the shared ledger. The cleaning notebook writes the compressed CSV locally. Customer Segmentation reads that file directly. The row-level ledger is excluded from GitHub.
4. Compare your tables with the committed outputs. Check the assertions, review the interpretation and rehearse using the project guides before recording.

## Data credits

Retail panel data from Berke, Calacci, Mahari, Yabe, Larson and Pentland, Open e-commerce 1.0, Harvard Dataverse, CC0 1.0. [Dataset](https://doi.org/10.7910/DVN/YGLYDY) · [Research paper](https://doi.org/10.1038/s41597-024-03329-6).

UK invoices from Daqing Chen (2015), Online Retail, UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cleaned CSV is an adapted dataset under the same license. Changes include type conversion, text normalization and removal of repeated lines. [Dataset](https://doi.org/10.24432/C5BW33).
