
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv

URL = "https://realpython.github.io/fake-jobs/"

# Récupérer la page web
response = requests.get(
    URL,
    timeout=30,
    headers={"User-Agent": "Mozilla/5.0"}
)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("div", class_="card-content")


job_list = []
for job in jobs:

    # 1. Titre du poste
    title_tag = job.find("h2", class_="title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    # 2. Nom de l'entreprise
    company_tag = job.find("h3", class_="company")
    company = company_tag.get_text(strip=True) if company_tag else ""

    # 3. Localisation
    location_tag = job.find("p", class_="location")
    location = location_tag.get_text(strip=True) if location_tag else ""

    # 4. URL de l'annonce
    link_tag = job.find("a", string="Apply")

    job_url = (
        urljoin(URL, link_tag["href"])
        if link_tag and link_tag.get("href")
        else ""
    )

    # Stocker les quatre informations
    job_list.append({
        "title": title,
        "company": company,
        "location": location,
        "url": job_url
    })

# Afficher les résultats
for job in job_list:
    print(job)

print(f"\nTotal des offres extraites : {len(job_list)}")

# Enregistrer les offres dans un fichier CSV
with open("jobs.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["title", "company", "location", "url"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(job_list)

print("\nLes offres ont été enregistrées dans jobs.csv !")