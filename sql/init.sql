CREATE TABLE IF NOT EXISTS stock_prices (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(50),
    price NUMERIC,
    open NUMERIC,
    high NUMERIC,
    low NUMERIC,
    volume BIGINT,
    timestamp TIMESTAMP,
    UNIQUE(symbol, timestamp)
);
