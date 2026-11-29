-- Egypt Real Estate vs Macro: SQL queries (SQLite dialect)
-- Table: merged_quarterly (from outputs/merged_quarterly_analysis.csv)
-- Only 7 rows (Q2 2017 – Q2 2023) after merging all sources

-- name: portfolio_summary
SELECT
    MIN(quarter) AS first_quarter,
    MAX(quarter) AS last_quarter,
    COUNT(*) AS n_quarters,
    ROUND(AVG(portfolio_return) * 100, 2) AS avg_quarterly_return_pct,
    ROUND(SUM(portfolio_return) * 100, 2) AS total_return_pct,
    ROUND(SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) * 100, 2) AS quarterly_volatility_pct,
    ROUND(AVG(portfolio_return) / NULLIF(SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)), 0), 4) AS sharpe_ratio
FROM merged_quarterly;

-- name: individual_stock_returns
SELECT
    'TMGH.CA' AS ticker,
    ROUND(AVG(TMGH.CA_return) * 100, 2) AS avg_q_return_pct,
    ROUND(SUM(TMGH.CA_return) * 100, 2) AS total_return_pct,
    ROUND(SQRT(AVG((TMGH.CA_return - (SELECT AVG(TMGH.CA_return) FROM merged_quarterly))^2)) * 100, 2) AS quarterly_volatility_pct
FROM merged_quarterly
UNION ALL
SELECT
    'EMFD.CA',
    ROUND(AVG(EMFD.CA_return) * 100, 2),
    ROUND(SUM(EMFD.CA_return) * 100, 2),
    ROUND(SQRT(AVG((EMFD.CA_return - (SELECT AVG(EMFD.CA_return) FROM merged_quarterly))^2)) * 100, 2)
FROM merged_quarterly
UNION ALL
SELECT
    'ORHD.CA',
    ROUND(AVG(ORHD.CA_return) * 100, 2),
    ROUND(SUM(ORHD.CA_return) * 100, 2),
    ROUND(SQRT(AVG((ORHD.CA_return - (SELECT AVG(ORHD.CA_return) FROM merged_quarterly))^2)) * 100, 2)
FROM merged_quarterly
UNION ALL
SELECT
    'OCDI.CA',
    ROUND(AVG(OCDI.CA_return) * 100, 2),
    ROUND(SUM(OCDI.CA_return) * 100, 2),
    ROUND(SQRT(AVG((OCDI.CA_return - (SELECT AVG(OCDI.CA_return) FROM merged_quarterly))^2)) * 100, 2)
FROM merged_quarterly
UNION ALL
SELECT
    'PHDC.CA',
    ROUND(AVG(PHDC.CA_return) * 100, 2),
    ROUND(SUM(PHDC.CA_return) * 100, 2),
    ROUND(SQRT(AVG((PHDC.CA_return - (SELECT AVG(PHDC.CA_return) FROM merged_quarterly))^2)) * 100, 2)
FROM merged_quarterly;

-- name: correlation_portfolio_vs_indicators
SELECT
    'usd_egp_qoq' AS indicator,
    ROUND(
        (SUM((portfolio_return - p_mean) * (usd_egp_qoq - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4) AS correlation
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(usd_egp_qoq) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((usd_egp_qoq - (SELECT AVG(usd_egp_qoq) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'cpi_yoy',
    ROUND(
        (SUM((portfolio_return - p_mean) * (cpi_yoy - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(cpi_yoy) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((cpi_yoy - (SELECT AVG(cpi_yoy) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'cpi_qoq',
    ROUND(
        (SUM((portfolio_return - p_mean) * (cpi_qoq - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(cpi_qoq) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((cpi_qoq - (SELECT AVG(cpi_qoq) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'supply_indicator',
    ROUND(
        (SUM((portfolio_return - p_mean) * (supply_indicator - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(supply_indicator) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((supply_indicator - (SELECT AVG(supply_indicator) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'economic_indicator',
    ROUND(
        (SUM((portfolio_return - p_mean) * (economic_indicator - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(economic_indicator) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((economic_indicator - (SELECT AVG(economic_indicator) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'demand_indicator_norm',
    ROUND(
        (SUM((portfolio_return - p_mean) * (demand_indicator_norm - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(demand_indicator_norm) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((demand_indicator_norm - (SELECT AVG(demand_indicator_norm) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'cost_indicator',
    ROUND(
        (SUM((portfolio_return - p_mean) * (cost_indicator - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(cost_indicator) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((cost_indicator - (SELECT AVG(cost_indicator) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'cash_flow_indicator',
    ROUND(
        (SUM((portfolio_return - p_mean) * (cash_flow_indicator - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(cash_flow_indicator) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((cash_flow_indicator - (SELECT AVG(cash_flow_indicator) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'construction_materials_cost',
    ROUND(
        (SUM((portfolio_return - p_mean) * (construction_materials_cost - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(construction_materials_cost) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((construction_materials_cost - (SELECT AVG(construction_materials_cost) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    'housing_units_supply',
    ROUND(
        (SUM((portfolio_return - p_mean) * (housing_units_supply - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(housing_units_supply) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((housing_units_supply - (SELECT AVG(housing_units_supply) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT
    're_public_expenditure_pct',
    ROUND(
        (SUM((portfolio_return - p_mean) * (re_public_expenditure_pct - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(portfolio_return) AS p_mean, AVG(re_public_expenditure_pct) AS f_mean,
            SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((re_public_expenditure_pct - (SELECT AVG(re_public_expenditure_pct) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly);

-- name: individual_stock_correlations
-- Correlations for each stock vs top indicators (easier to read in Python/pandas, kept here for completeness)
SELECT 'OCDI.CA' AS ticker, 'economic_indicator' AS indicator,
    ROUND(
        (SUM((OCDI.CA_return - p_mean) * (economic_indicator - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4) AS correlation
FROM merged_quarterly,
    (SELECT AVG(OCDI.CA_return) AS p_mean, AVG(economic_indicator) AS f_mean,
            SQRT(AVG((OCDI.CA_return - (SELECT AVG(OCDI.CA_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((economic_indicator - (SELECT AVG(economic_indicator) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT 'OCDI.CA', 'construction_materials_cost',
    ROUND(
        (SUM((OCDI.CA_return - p_mean) * (construction_materials_cost - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(OCDI.CA_return) AS p_mean, AVG(construction_materials_cost) AS f_mean,
            SQRT(AVG((OCDI.CA_return - (SELECT AVG(OCDI.CA_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((construction_materials_cost - (SELECT AVG(construction_materials_cost) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly)
UNION ALL
SELECT 'TMGH.CA', 'usd_egp_qoq',
    ROUND(
        (SUM((TMGH.CA_return - p_mean) * (usd_egp_qoq - f_mean)) /
        (COUNT(*) * p_std * f_std)), 4)
FROM merged_quarterly,
    (SELECT AVG(TMGH.CA_return) AS p_mean, AVG(usd_egp_qoq) AS f_mean,
            SQRT(AVG((TMGH.CA_return - (SELECT AVG(TMGH.CA_return) FROM merged_quarterly))^2)) AS p_std,
            SQRT(AVG((usd_egp_qoq - (SELECT AVG(usd_egp_qoq) FROM merged_quarterly))^2)) AS f_std
     FROM merged_quarterly);

-- name: regime_analysis_inflation
SELECT
    CASE WHEN cpi_yoy > (SELECT AVG(cpi_yoy) FROM merged_quarterly) THEN 'High Inflation' ELSE 'Low Inflation' END AS regime,
    COUNT(*) AS n,
    ROUND(AVG(portfolio_return) * 100, 2) AS mean_return_pct,
    ROUND(SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly WHERE cpi_yoy > (SELECT AVG(cpi_yoy) FROM merged_quarterly)))^2)) * 100, 2) AS std_dev_pct
FROM merged_quarterly
GROUP BY regime;

-- name: regime_analysis_fx
SELECT
    CASE WHEN usd_egp_qoq > 0 THEN 'EGP Depreciation' ELSE 'EGP Appreciation/Stable' END AS regime,
    COUNT(*) AS n,
    ROUND(AVG(portfolio_return) * 100, 2) AS mean_return_pct,
    ROUND(SQRT(AVG((portfolio_return - (SELECT AVG(portfolio_return) FROM merged_quarterly WHERE usd_egp_qoq > 0))^2)) * 100, 2) AS std_dev_pct
FROM merged_quarterly
GROUP BY regime;

-- name: regime_analysis_economic_quartile
SELECT
    CASE
        WHEN economic_indicator <= (SELECT MIN(economic_indicator) + (MAX(economic_indicator) - MIN(economic_indicator)) * 0.25 FROM merged_quarterly) THEN 'Q1 (Low)'
        WHEN economic_indicator <= (SELECT MIN(economic_indicator) + (MAX(economic_indicator) - MIN(economic_indicator)) * 0.50 FROM merged_quarterly) THEN 'Q2'
        WHEN economic_indicator <= (SELECT MIN(economic_indicator) + (MAX(economic_indicator) - MIN(economic_indicator)) * 0.75 FROM merged_quarterly) THEN 'Q3'
        ELSE 'Q4 (High)'
    END AS quartile,
    COUNT(*) AS n,
    ROUND(AVG(portfolio_return) * 100, 2) AS mean_return_pct
FROM merged_quarterly
GROUP BY quartile
ORDER BY quartile;

-- name: lead_lag_economic_indicator
WITH lags AS (
    SELECT
        lag,
        ROUND(
            (SUM((portfolio_return - p_mean) * (economic_indicator_lag - f_mean)) /
            (COUNT(*) * p_std * f_std)), 4) AS correlation,
        COUNT(*) AS n
    FROM (
        SELECT
            portfolio_return,
            economic_indicator AS economic_indicator_lag,
            LAG(economic_indicator, 2) OVER (ORDER BY quarter) AS economic_indicator_lag_m2,
            LAG(economic_indicator, 1) OVER (ORDER BY quarter) AS economic_indicator_lag_m1,
            LEAD(economic_indicator, 1) OVER (ORDER BY quarter) AS economic_indicator_lag_p1,
            LEAD(economic_indicator, 2) OVER (ORDER BY quarter) AS economic_indicator_lag_p2,
            AVG(portfolio_return) OVER () AS p_mean,
            AVG(economic_indicator) OVER () AS f_mean,
            SQRT(AVG((portfolio_return - AVG(portfolio_return) OVER ())^2) OVER ()) AS p_std,
            SQRT(AVG((economic_indicator - AVG(economic_indicator) OVER ())^2) OVER ()) AS f_std
        FROM merged_quarterly
    )
    CROSS JOIN (VALUES (-2), (-1), (0), (1), (2)) AS l(lag)
    WHERE economic_indicator_lag IS NOT NULL
    GROUP BY lag
)
SELECT * FROM lags ORDER BY lag;