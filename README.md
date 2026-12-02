# Assessing the Economic Contribution of Tourism and Gaming Sectors in Macao (2018–2024)

A completed CISC7204 team semester project at the University of Macau. Hongxi Li was responsible for the dashboard visualizations, interface, and communication of results. Data preparation and regression modelling in the original team project were shared with teammates. This individual public edition reproduces the descriptive part of the work from independently cited published aggregates.

## Research questions and method

- How did visitor arrivals and gross gaming revenue move through the pandemic and recovery? Divide each annual measure by its own 2019 value and multiply by 100.
- How important was gaming to Macao's economy during the recovery? Divide gaming gross value added by all-industry gross value added at current prices. The denominator excludes taxes on imports.

## Findings

In 2024, visitor arrivals reached **88.6%** of their 2019 level, while gross revenue from games of fortune reached **77.5%**. Gaming accounted for **43.3%** of economy-wide gross value added in 2024, up from **38.4%** in 2023.

![Indexed visitor arrivals and gross gaming revenue by year](recovery.png)

![Gaming share of total gross value added in 2023 and 2024](gaming-share.png)

Annual aggregates hide seasonal patterns and changes in visitor composition. They cannot identify the share of revenue attributable to tourists, and the co-movement does not establish causation. Gross gaming revenue measures receipts, while gross value added measures output after intermediate consumption.

## Data sources and use

The two small CSV files contain attributed aggregate figures transcribed from public government releases for educational analysis. The source publications remain subject to their publishers’ terms. No general licence to redistribute the source documents, datasets, or team files is asserted.

- Visitor arrivals — [Macao Yearbook 2023, App. 20 (2018–2019)](https://yearbook.gcs.gov.mo/uploads/yearbook_pdf/2023/myb2023cAP20.pdf), [Yearbook 2024, App. 19 (2020–2023)](https://yearbook.gcs.gov.mo/uploads/yearbook_pdf/2024/myb2024eAP19.pdf) and [DSEC 2024 release](https://www.dsec.gov.mo/en-US/Home/News?id=30291). Units are arrivals, including repeat visits.
- Gross revenue from games of fortune — [DICJ 2018–2023 table](https://www.dicj.gov.mo/web/en/information/DadosEstat/2023/content.html) and [DICJ December 2024 cumulative value](https://www.dicj.gov.mo/web/EN/information/DadosEstat_mensal/2025/index.html). Units are millions of Macao patacas (MOP).
- Gaming and all-industry GVA — [DSEC, Industrial Structure 2024, table “Changes by economic activity at producers’ prices”](https://www.dsec.gov.mo/getAttachment/a1655552-bf2b-48e5-9dda-a29541a53098/E_PIBP_FR_2024_Y.aspx). Units are millions of MOP.

## Reproduce

Download or clone this repository. Use Python 3.10 or newer and run from the repository folder.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analyze.py
```

The script regenerates both charts and prints the three 2024 percentages. The aggregated inputs are included. To verify them, compare the CSV values with the linked tables.

[Portfolio and annual dashboard](https://lihongxi0512.github.io/data-science-portfolio/) · [Original team visualization archive on Hugging Face (course access)](https://huggingface.co/CISC7204/dashboard_visualization)
