CREATE SCHEMA IF NOT EXISTS clean;

DROP VIEW IF EXISTS clean.finance_economics;
CREATE VIEW clean.finance_economics AS
SELECT
    trade_date::DATE                              AS trade_date,
    stock_index,
    open_price::NUMERIC(12,2)                     AS open_price,
    close_price::NUMERIC(12,2)                    AS close_price,
    daily_high::NUMERIC(12,2)                     AS daily_high,
    daily_low::NUMERIC(12,2)                      AS daily_low,
    trading_volume::BIGINT                        AS trading_volume,
    gdp_growth_pct::NUMERIC(6,2)                  AS gdp_growth_pct,
    inflation_rate_pct::NUMERIC(6,2)              AS inflation_rate_pct,
    unemployment_rate_pct::NUMERIC(6,2)           AS unemployment_rate_pct,
    interest_rate_pct::NUMERIC(6,2)               AS interest_rate_pct,
    consumer_confidence_index::INT                AS consumer_confidence_index,
    government_debt_billion_usd::BIGINT           AS government_debt_billion_usd,
    corporate_profits_billion_usd::BIGINT         AS corporate_profits_billion_usd,
    forex_usd_eur::NUMERIC(6,2)                   AS forex_usd_eur,
    forex_usd_jpy::NUMERIC(8,2)                   AS forex_usd_jpy,
    crude_oil_price_usd_per_barrel::NUMERIC(8,2)  AS crude_oil_price_usd_per_barrel,
    gold_price_usd_per_ounce::NUMERIC(10,2)       AS gold_price_usd_per_ounce,
    real_estate_index::NUMERIC(10,2)              AS real_estate_index,
    retail_sales_billion_usd::BIGINT              AS retail_sales_billion_usd,
    bankruptcy_rate_pct::NUMERIC(6,2)             AS bankruptcy_rate_pct,
    mergers_acquisitions_deals::INT               AS mergers_acquisitions_deals,
    venture_capital_funding_billion_usd::NUMERIC(8,2) AS venture_capital_funding_billion_usd,
    consumer_spending_billion_usd::BIGINT         AS consumer_spending_billion_usd,
    close_price::NUMERIC / open_price::NUMERIC - 1 AS daily_return,
    (daily_high::NUMERIC - daily_low::NUMERIC) / daily_low::NUMERIC AS daily_range_pct,
    LOG(trading_volume::BIGINT) AS log_volume,
    DATE_TRUNC('month', trade_date::DATE) AS month
FROM raw.finance_economics
WHERE trade_date IS NOT NULL;