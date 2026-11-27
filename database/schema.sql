-- Marketplace baseline schema (PostgreSQL)
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE IF NOT EXISTS categories (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name        VARCHAR(120) NOT NULL,
    slug        VARCHAR(140) NOT NULL UNIQUE,
    parent_id   UUID REFERENCES categories(id),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS users (
    id           UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    full_name    VARCHAR(160) NOT NULL,
    email        VARCHAR(180) NOT NULL UNIQUE,
    role         VARCHAR(30)  NOT NULL CHECK (role IN ('CUSTOMER','SELLER','ADMIN')),
    created_at   TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS products (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    seller_id     UUID NOT NULL REFERENCES users(id),
    category_id   UUID NOT NULL REFERENCES categories(id),
    title         VARCHAR(200) NOT NULL,
    description   TEXT NOT NULL,
    price_inr     NUMERIC(12,2) NOT NULL CHECK (price_inr >= 0),
    stock         INTEGER NOT NULL CHECK (stock >= 0),
    image_url     TEXT NOT NULL,
    condition     VARCHAR(20) NOT NULL DEFAULT 'NEW' CHECK (condition IN ('NEW','USED','REFURBISHED')),
    version       INTEGER NOT NULL DEFAULT 1,
    active        BOOLEAN NOT NULL DEFAULT TRUE,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_products_category ON products(category_id);
CREATE INDEX IF NOT EXISTS idx_products_price ON products(price_inr);
CREATE INDEX IF NOT EXISTS idx_products_stock ON products(stock);
CREATE INDEX IF NOT EXISTS idx_products_active ON products(active);
CREATE INDEX IF NOT EXISTS idx_products_title_desc ON products USING GIN (to_tsvector('english', coalesce(title,'') || ' ' || coalesce(description,'')));

CREATE TABLE IF NOT EXISTS search_events (
    id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_uid  VARCHAR(120) NOT NULL,
    query_text     TEXT NOT NULL,
    category_slug  VARCHAR(140),
    max_price_inr  NUMERIC(12,2),
    results_count  INTEGER NOT NULL DEFAULT 0,
    created_at     TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS view_events (
    id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_uid  VARCHAR(120) NOT NULL,
    product_id     UUID NOT NULL REFERENCES products(id),
    created_at     TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS purchase_events (
    id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_uid  VARCHAR(120) NOT NULL,
    product_id     UUID NOT NULL REFERENCES products(id),
    quantity       INTEGER NOT NULL CHECK (quantity > 0),
    unit_price_inr NUMERIC(12,2) NOT NULL,
    created_at     TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
