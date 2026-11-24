
import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"

response = requests.get(URL)
response.raise_for_status()
html_content = response.text
soup = BeautifulSoup(html_content, "html.parser")

print("Page récupérée avec succès !")
print("Titre de la page :", soup.title.get_text(strip=True))
