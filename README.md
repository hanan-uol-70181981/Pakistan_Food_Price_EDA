# From Market to Kitchen: Pakistan Food Price Trends

## Project overview
This project explores monthly retail prices for food commodities across five Pakistani cities. It uses descriptive statistics and ten required chart types, with an interactive Streamlit dashboard.

## Dataset
- Dataset: Pakistan monthly retail food and fuel prices (WFP source)
- CSV file name: `pak_food_prices.csv` (downloaded CSV filename from the Hugging Face dataset repository)
- Rows: 14,430
- Columns: 12
- Coverage: January 2004 to October 2026 in this snapshot; five cities (Karachi, Lahore, Multan, Peshawar and Quetta)
- Primary source: World Food Programme (WFP), VAM Food Price Database, distributed through the Humanitarian Data Exchange (HDX)
- Dataset mirror / normalized CSV and data card: https://huggingface.co/datasets/junaid008/pak_food_prices
- Original source dataset: https://data.humdata.org/dataset/wfp-food-prices-for-pakistan
- License stated by dataset card: Creative Commons Attribution for Intergovernmental Organisations 3.0 (CC BY-IGO 3.0)
- Attribution: World Food Programme (WFP), *Pakistan - Food Prices*, VAM food price database; underlying sources include FAO FPMA/GIEWS and Pakistan Bureau of Statistics. The normalized mirror was prepared by the pakdata repository; WFP does not endorse that mirror.

**Important:** Dataset snapshots can be updated. Always report the actual row count, date range and missing values from the downloaded CSV rather than assuming they are unchanged.

## Research questions
1. How do selected commodity prices change over time?
2. How do prices differ between the five cities for the same commodity?
3. Which city has the highest average price for the selected commodity?
4. How spread out are prices, and are there unusual observations?
5. How does the distribution of observations vary by city?

## Folder structure
```text
Pakistan_Food_Price_EDA/
├── data/
│   └── pak_food_prices.csv
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── charts.py
├── filters.py
├── requirements.txt
└── README.md
```

## How to run in Google Colab
1. Open https://colab.research.google.com/
2. Upload `notebooks/analysis.ipynb` or create a new notebook.
3. Run the cells from top to bottom. The notebook reads the CSV from the public dataset URL, so you do not need to install Python on your laptop.
4. Download the generated cleaned CSV and charts if required.

## How to run the dashboard locally
1. Install Python 3.10 or newer.
2. Open a terminal in the project folder.
3. Run `pip install -r requirements.txt`.
4. Run `streamlit run app.py`.
5. If `data/pak_food_prices.csv` exists, the app reads it. Otherwise it reads the public CSV URL directly.

## Dashboard features
- Date range filter
- Category dropdown
- Commodity dropdown (one commodity at a time so prices with different units are not mixed)
- City multi-select
- Province multi-select
- Numerical price range slider
- Text search
- Reset filters button
- KPI cards and ten required charts
- Download filtered data

All charts use the same filtered dataframe and therefore update together.

## Data cleaning
The code:
- removes exact duplicate rows,
- converts the date column to datetime,
- converts numerical columns to numeric types,
- trims text columns,
- removes rows missing essential analysis fields,
- removes non-positive prices,
- derives year and month from the date.

Do not claim that missing values or duplicates existed unless your notebook's printed checks confirm that they did.

## Interpretation cautions
- Price units differ (KG, L, Dozen, Day). Do not compare raw prices across different commodities as if they shared one unit.
- The dataset includes some fuel and wage records as well as food. Use the category filter to restrict the view to food categories.
- The dataset represents five markets/cities, not every city in Pakistan.
- This is a dataset of published/modelled price estimates and may be revised by the source.

## Required attribution
World Food Programme (WFP). *Pakistan - Food Prices* (WFP VAM food price database; sources include FAO FPMA/GIEWS and Pakistan Bureau of Statistics). Humanitarian Data Exchange: https://data.humdata.org/dataset/wfp-food-prices-for-pakistan. Dataset mirror and normalized CSV: https://huggingface.co/datasets/junaid008/pak_food_prices. License: CC BY-IGO 3.0 as stated in the dataset card.

## Main insights
Add your actual findings here after running the notebook. Do not invent results. Include at least three evidence-based findings with the relevant commodity, city and date range.
