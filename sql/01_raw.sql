CREATE SCHEMA IF NOT EXISTS raw;

CREATE TABLE IF NOT EXISTS raw.finance_economics (
    trade_date                          TEXT,
    stock_index                         TEXT,
    open_price                          TEXT,
    close_price                         TEXT,
    daily_high                          TEXT,
    daily_low                           TEXT,
    trading_volume                      TEXT,
    gdp_growth_pct                      TEXT,
    inflation_rate_pct                  TEXT,
    unemployment_rate_pct               TEXT,
    interest_rate_pct                   TEXT,
    consumer_confidence_index           TEXT,
    government_debt_billion_usd         TEXT,
    corporate_profits_billion_usd       TEXT,
    forex_usd_eur                       TEXT,
    forex_usd_jpy                       TEXT,
    crude_oil_price_usd_per_barrel      TEXT,
    gold_price_usd_per_ounce            TEXT,
    real_estate_index                   TEXT,
    retail_sales_billion_usd            TEXT,
    bankruptcy_rate_pct                 TEXT,
    mergers_acquisitions_deals          TEXT,
    venture_capital_funding_billion_usd TEXT,
    consumer_spending_billion_usd       TEXT
);