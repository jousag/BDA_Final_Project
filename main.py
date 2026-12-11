import f_library

def main():

    # The holdings of the ETFs are retrieved from Yahoo Finance
    botz_holdings = f_library.get_eft_holdings("BOTZ")
    aiq_holdings = f_library.get_eft_holdings("AIQ")
    robo_holdings = f_library.get_eft_holdings("ROBO")
    arty_holdings = f_library.get_eft_holdings("ARTY")


    unique_companies = f_library.get_unique_companies(botz_holdings, aiq_holdings, robo_holdings, arty_holdings)
    # print("Unique companies across all ETFs:")
    # print(unique_list_of_companies)

    market_caps_df = f_library.get_market_caps(unique_companies)
    # print("Market caps of unique companies:")
    # for company, market_cap in market_caps_df.items():
    #     print(f"{company}: {market_cap}")

    f_library.draw_market_caps(market_caps_df)

main()