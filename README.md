# Job Listings Scraper

A Python web scraping project that extracts job listings from the [Fake Python Jobs](https://realpython.github.io/fake-jobs/) website.

## Features

The scraper extracts the following information for each job listing:
- Job title
- Company name
- Location
- Job detail page URL

The extracted data is exported to a CSV file named `jobs.csv`.

## Technologies

- Python
- Requests
- BeautifulSoup
- CSV

## Installation

Clone the repository:

```bash
git clone https://github.com/Zobinou/Projet_Data-Web-Scraping.git
cd Projet_Data-Web-Scraping
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the scraper:

```bash
python scraper.py
```

The results will be saved in `jobs.csv`.

## Data Source

[Fake Python Jobs](https://realpython.github.io/fake-jobs/)

## Author

GitHub: [Zobinou](https://github.com/Zobinou)

## Roadmap Project

https://roadmap.sh/projects/job-listings-scraper