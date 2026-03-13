-- 1. CAMPAIGN EFFICIENCY REPORT
-- Goal: Find which sources have the best 'Cost Per Wallet Connect'
-- Requirement: Metrics & Actionable Insights
SELECT 
    source, 
    SUM(spend) AS total_spend, 
    SUM(wallet_connects) AS total_wallets,
    ROUND(SUM(spend) / SUM(wallet_connects), 2) AS cost_per_wallet_connect
FROM smartmedia_data
GROUP BY source
ORDER BY cost_per_wallet_connect ASC;


-- 2. HIGH-CONVERSION "TOKEN DROP" ANALYSIS
-- Goal: Identify specific campaigns that are best at converting wallet holders into token claimants.
-- Requirement: Uncovering patterns & Identifying growth opportunities
SELECT 
    campaign_name,
    source,
    wallet_connects,
    tokens_claimed,
    ROUND((CAST(tokens_claimed AS FLOAT) / wallet_connects) * 100, 2) AS claim_conversion_rate
FROM smartmedia_data
WHERE wallet_connects > 50  -- Filtering out low-volume data for statistical significance
ORDER BY claim_conversion_rate DESC
LIMIT 10;


-- 3. ATTRIBUTION MAPPING CHECK (QA)
-- Goal: Ensure there are no nulls or 'unmapped' sources in the data.
-- Requirement: Conduct quality assurance on reporting outputs
SELECT 
    source, 
    COUNT(*) as record_count
FROM smartmedia_data
WHERE source IS NULL OR source = ''
GROUP BY source;


-- 4. SCALABILITY TRENDS
-- Goal: See if spend is actually driving more Web3 engagement over time.
-- Requirement: Build measurement plans around campaign performance
SELECT 
    strftime('%Y-%m', date) AS month,
    SUM(spend) AS monthly_spend,
    SUM(tokens_claimed) AS monthly_tokens
FROM smartmedia_data
GROUP BY month
ORDER BY month;
