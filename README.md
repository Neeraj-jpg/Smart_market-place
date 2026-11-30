# Smart Marketplace Search and Real Time Analytics System

Smart Marketplace Search and Real Time Analytics System is a full-stack marketplace prototype for buying and selling products. It combines a modern React + TypeScript frontend, a Spring Boot REST API, and a PostgreSQL data model. The current release delivers the **Session 1 baseline**: catalogue ingestion, exact linear scan search, correctness oracle verification, and reproducible cost-model experiments.

## Highlights

- **Marketplace experience**: Browse products with category, price, and availability filters; high-quality product imagery; seller listing flow.
- **Session 1 Baseline Lab**: Run an exact linear scan over the catalogue, compare against a correctness oracle, and inspect RAM / external-memory / work-span cost metrics.
- **Reproducible artifacts**: 20-record hand-trace fixture, expected vs observed results, cost-model sheet, and experiment script under `artifacts/L01_T01/`.
- **Production-oriented stack**: React + TypeScript + Vite frontend, Spring Boot backend, PostgreSQL schema and seed.

## Project Structure

```text
marketplace/
├── frontend/                  # React + TypeScript + Vite app
│   ├── src/
│   │   ├── components/        # UI components
│   │   ├── data/              # Fixture + generated catalogue
│   │   ├── lib/               # Baseline scan, oracle, metrics
│   │   └── pages/             # Marketplace, Baseline Lab, Sell Product
├── backend/                   # Spring Boot (Java 11+, Spring Boot 2.7)
│   └── src/main/java/com/marketflow/
│       ├── config/            # CORS, data seeder
│       ├── controller/        # Product & baseline APIs
│       ├── dto/               # Request/response models
│       ├── model/             # JPA entities
│       ├── repository/        # Spring Data repositories
│       └── service/           # Product & baseline scan services
├── database/
│   ├── schema.sql             # PostgreSQL schema
│   └── seed.sql               # Seed notes/fixture SQL
└── artifacts/
    └── L01_T01/
        ├── fixture_20_products.csv
        ├── hand_trace.md
        ├── cost_model_sheet.csv
        ├── baseline_experiment.py
        ├── experiment_results.json
        └── ARTIFACT_L01_T01.md
```

## Session 1 Baseline

**Problem:** Find all in-stock laptops below a price limit (baseline scenario: `category=Laptops`, `maxPriceInr=60000`, `inStockOnly=true`).

**Baseline method:** Exact linear scan over the catalogue.
- **Correctness oracle:** Independent reference filter; observed IDs must exactly match expected IDs.
- **RAM model:** 3 predicate checks per record (`category`, `stock`, `price`) → comparisons = `3N`.
- **External-memory model:** Contiguous scan with block size `B` → block transfers = `ceil(N/B)`.
- **Work-span model:** Ideal PRAM with `p` processors → work = `3N`, span = `3*ceil(N/p)+ceil(log2(p))`.

**Reproduced experiment (seeded):**

| N | Matches | Comparisons | Block Transfers (B=4) | RAM Time (ms) | Work | Span (p=4) | Ideal Speedup | Oracle |
|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| 20 | 9 | 60 | 5 | ~0.006 | 60 | 17 | 3.53× | PASS |
| 200 | 18 | 600 | 50 | ~0.035 | 600 | 152 | 3.95× | PASS |
| 1000 | 50 | 3000 | 250 | ~0.129 | 3000 | 752 | 3.99× | PASS |

## Running the Frontend

```bash
cd frontend
npm install
npm run dev
```

Build for production:

```bash
npm run build
npm run preview
```

## Running the Backend

### Prerequisites
- Java 11+ (Java 17 recommended for newer Spring Boot versions; this project targets Spring Boot 2.7.x for Java 11 compatibility)
- Maven 3.8+
- PostgreSQL 14+

### Configure database
Create a PostgreSQL database and set environment variables as needed:

```bash
export DB_URL=jdbc:postgresql://localhost:5432/marketflow
export DB_USERNAME=postgres
export DB_PASSWORD=postgres
```

### Start API

```bash
cd backend
mvn spring-boot:run
```

The API starts at `http://localhost:8080`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/products` | List active products |
| GET | `/api/products/{id}` | Get product by ID |
| POST | `/api/products` | Create a product listing |
| POST | `/api/baseline/scan` | Run Session 1 baseline scan with cost metrics |

### Baseline scan request

```json
{
  "category": "Laptops",
  "maxPriceInr": 60000,
  "inStockOnly": true,
  "blockSize": 4,
  "processors": 4
}
```

## Database

- `database/schema.sql` contains the PostgreSQL schema for users, categories, products, and event tables.
- The backend includes a `DataSeeder` that inserts the 20-product Session 1 fixture when the product table is empty.

## Reproduce Session 1 Artifact

```bash
python3 artifacts/L01_T01/baseline_experiment.py
```

Outputs:
- Console summary for N=20, 200, 1000
- `artifacts/L01_T01/experiment_results.json`

## Notes

- Session 1 uses an exact linear scan as the correctness baseline. Later sessions can replace or augment this with indexes, compact summaries, vector retrieval, and hybrid ranking while keeping this baseline as the reference oracle.
- External image URLs are used for high-quality product visuals; in production, images should be stored in managed object storage with validation and CDN delivery.
