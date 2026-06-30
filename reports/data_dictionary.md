# Data Dictionary

## 1. 01_fund_master.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | Unique AMFI scheme code |
| scheme_name | TEXT | Mutual fund scheme name |
| fund_house | TEXT | Asset Management Company |
| category | TEXT | Fund category |
| sub_category | TEXT | Fund sub-category |
| risk_category | TEXT | Risk classification |

**Source:** AMFI India

---

## 2. 02_nav_history.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | AMFI scheme code |
| date | DATE | NAV date |
| nav | REAL | Net Asset Value |

**Source:** MFAPI

---

## 3. 03_aum_by_fund_house.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| fund_house | TEXT | Asset Management Company |
| category | TEXT | Fund category |
| aum_cr | REAL | Assets Under Management (Crores) |

**Source:** AMFI India

---

## 4. 04_monthly_sip_inflows.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| month | TEXT | Reporting month |
| sip_inflow_cr | REAL | SIP inflow in Crores |

**Source:** AMFI India

---

## 5. 05_category_inflows.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| category | TEXT | Mutual fund category |
| month | TEXT | Reporting month |
| inflow_cr | REAL | Net inflow in Crores |

**Source:** AMFI India

---

## 6. 06_industry_folio_count.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| month | TEXT | Reporting month |
| folio_count | INTEGER | Number of investor folios |

**Source:** AMFI India

---

## 7. 07_scheme_performance.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | AMFI scheme code |
| return_1yr_pct | REAL | One-year return (%) |
| return_3yr_pct | REAL | Three-year return (%) |
| return_5yr_pct | REAL | Five-year return (%) |
| expense_ratio_pct | REAL | Expense ratio (%) |

**Source:** AMFI India

---

## 8. 08_investor_transactions.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| transaction_id | INTEGER | Transaction identifier |
| transaction_date | DATE | Date of transaction |
| transaction_type | TEXT | SIP, Lumpsum or Redemption |
| amount_inr | REAL | Transaction amount |
| state | TEXT | Investor state |
| kyc_status | TEXT | KYC verification status |

**Source:** Simulated Mutual Fund Dataset

---

## 9. 09_portfolio_holdings.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | Scheme code |
| company_name | TEXT | Company held |
| sector | TEXT | Industry sector |
| holding_pct | REAL | Portfolio allocation (%) |

**Source:** AMFI India

---

## 10. 10_benchmark_indices.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| date | DATE | Trading date |
| index_name | TEXT | Benchmark index |
| close_value | REAL | Closing index value |

**Source:** NSE/BSE Market Data