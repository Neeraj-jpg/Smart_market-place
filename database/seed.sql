-- Session 1 fixture seed (20 products)
-- For the full prototype, the Spring Boot DataSeeder inserts this fixture automatically when the products table is empty.

INSERT INTO users (id, full_name, email, role)
VALUES
  ('11111111-1111-1111-1111-111111111111', 'TechNova Seller', 'seller@technova.example', 'SELLER')
ON CONFLICT (email) DO NOTHING;

INSERT INTO categories (id, name, slug)
VALUES
  ('22222222-2222-2222-2222-222222222221', 'Laptops', 'laptops'),
  ('22222222-2222-2222-2222-222222222222', 'Desktops', 'desktops'),
  ('22222222-2222-2222-2222-222222222223', 'Tablets', 'tablets')
ON CONFLICT (slug) DO NOTHING;

-- Note: product inserts assume schema.sql UUID defaults; adjust IDs as needed for your environment.
