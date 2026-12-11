import yfinance as yf
import matplotlib.pyplot as plt


# This function retrieves the top holdings of a given ETF ticker using the yfinance library. 
def get_eft_holdings(eft_ticker):
    holdings = yf.Ticker(eft_ticker).funds_data.top_holdings
    if holdings is None or holdings.empty:
        raise ValueError("Yahoo returned no holdings data for the given ETF ticker.")
    holdings = holdings.reset_index()
    companies = {}
    for symbol, company in (
        holdings[["Symbol", "Name"]]
        .dropna()
        .itertuples(index=False, name=None)
    ):
        companies[company] = symbol
    return companies

# This function takes multiple datasets as input and returns a dictionary of unique companies across all datasets.
def get_unique_companies(*datasets):
    unique_companies = {}
    for dataset in datasets:
        for company, ticker in dataset.items():
            if company not in unique_companies:
                unique_companies[company] = ticker
    return unique_companies

#This function retrieves the market capitalization of a list of companies using the yfinance library.
def get_market_caps(companies):
    market_caps = {}
    for company in companies:
        stock = yf.Ticker(companies[company])
        market_cap = stock.info.get("marketCap")
        market_caps[company] = market_cap
    return market_caps

# This function takes a dictionary of market capitalizations and creates a pie chart.
def draw_market_caps(market_caps):
    companies = list(market_caps.keys())
    caps = list(market_caps.values())

    plt.pie(caps, labels=companies, autopct='%1.1f%%', startangle=140)  
    plt.show()



