
# 📊 YLeads – Yelp Business Leads Scraper

## 🔥 Overview

**YLeads** is a production-ready scraping tool designed to extract **business leads** from Yelp.
It supports **two providers**:

* **`yelp_api`**: Uses the official [Yelp Fusion API](https://www.yelp.com/developers/documentation/v3) (stable, no captcha, recommended).
* **`yelp_html`**: Headless scraping with Playwright (experimental; may trigger captchas).

The output is a clean **CSV file** containing structured business information:
`name, phone, address, city, rating, review_count, categories, yelp_url, website (optional)`

---

## ⚙️ Features

* 🔑 Dual provider: choose between API or HTML scraping.
* 📦 Clean project architecture (`fetcher`, `parser`, `storage`, `source`).
* 🛡️ Proxy + session management (HTML mode).
* 📂 Outputs to CSV for easy integration with CRM tools.
* 🧩 Extensible: easy to add new providers (e.g., Google Places).
* 🚀 Built for freelancers/lead-generation agencies.

---

## 🏗️ Project Structure

```bash
app/
 ├─ cli.py               # CLI entrypoint
 ├─ config/              # Settings & environment variables
 ├─ fetcher/             # Browser/session management
 ├─ models/              # Pydantic models (Company, etc.)
 ├─ normalizers/         # Data cleaning (phones, emails)
 ├─ source/
 │   ├─ yelp/            # HTML scraping strategy
 │   └─ yelp_fusion/     # Fusion API strategy
 └─ storage/             # Output handlers (CSV, DB-ready)
```

---

## 🚀 Quickstart

### 1. Install Dependencies

```bash
git clone https://github.com/hadiiskaargar/yleads.git
cd yleads
pip install -r requirements.txt
```

### 2. Setup Environment

Create `.env` file:

```bash
YELP_API_KEY=YOUR_REAL_YELP_FUSION_API_KEY
HEADLESS=True
MAX_PAGES=5
TIMEOUT_MS=15000
```

> ⚠️ Do not commit `.env`. Instead, provide `.env.example` in the repo.

### 3. Run Scraper

#### Using Yelp API (Recommended)

```bash
python -m app.cli --provider yelp_api --term "coffee" --loc "New York, NY" --limit 20 --out data/coffee.csv
```

#### Using HTML Scraper (Experimental)

```bash
python -m app.cli --provider yelp_html --term "pizza" --loc "San Francisco, CA" --limit 10 --out data/pizza.csv
```

---

## 🎥 Demo

![Demo](docs/YLeads.gif)

---

## 📊 Sample Output (coffee in New York)

| name               | phone      | address                     | city     | rating | review\_count | categories             | yelp\_url                                                |
| ------------------ | ---------- | --------------------------- | -------- | ------ | ------------- | ---------------------- | -------------------------------------------------------- |
| Joe Coffee Company | (212) 924… | 405 W 23rd St, New York, NY | New York | 4.5    | 132           | Coffee & Tea, Bakeries | [https://www.yelp.com/biz/…](https://www.yelp.com/biz/…) |
| Think Coffee       | (212) 255… | 73 8th Ave, New York, NY    | New York | 4.0    | 210           | Coffee & Tea           | [https://www.yelp.com/biz/…](https://www.yelp.com/biz/…) |

> 📂 Full sample available at: [`examples/coffee_ny.csv`](examples/coffee_ny.csv)

---

## 🧠 Roadmap

* [ ] Enrichment module to fetch **official website** + opening hours.
* [ ] Add **Google Places API provider**.
* [ ] Store leads directly into **PostgreSQL / Airtable**.
* [ ] Integrate with **n8n / Zapier** for workflow automation.

---

## 🛡️ Disclaimer

* This project is for **educational and portfolio purposes**.
* Respect Yelp’s [Terms of Service](https://www.yelp.com/static?p=tos) when using HTML scraping.
* Recommended mode: **`yelp_api`** with an official API key.

---

## 📜 License

MIT License – feel free to fork and adapt.

