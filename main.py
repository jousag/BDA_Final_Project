import function_library

def main():

    # The holdings of the ETFs are retrieved from Yahoo Finance
    botz_holdings = function_library.get_eft_holdings("BOTZ")
    aiq_holdings = function_library.get_eft_holdings("AIQ")
    robo_holdings = function_library.get_eft_holdings("ROBO")
    arty_holdings = function_library.get_eft_holdings("ARTY")

    # The unique companies across all ETFs are retrieved and stored into one dictionary
    unique_companies = function_library.get_unique_companies(botz_holdings, aiq_holdings, robo_holdings, arty_holdings)
    # print("Unique companies across all ETFs:")
    # print(unique_list_of_companies)

    # The market capitalizations of the unique companies are retrieved and stored into a dictionary
    market_caps_df = function_library.get_market_caps(unique_companies)
    # print("Market caps of unique companies:")
    # for company, market_cap in market_caps_df.items():
    #     print(f"{company}: {market_cap}")

    # The market capitalizations are visualized in a pie chart
    function_library.draw_market_caps(market_caps_df)
    # piechart is not the best way to visualize this data, I used this for testing. -Joose

main()