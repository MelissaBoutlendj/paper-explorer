import os

import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENALEX_API_KEY")
if not API_KEY:
    raise SystemExit("OPENALEX_API_KEY is missing: check your .env file")

# The key goes in a header, never in the URL (so it can't leak in error messages)
HEADERS = {"Authorization": f"Bearer {API_KEY}"}

URL = "https://api.openalex.org/works"
params = {
    "filter": ",".join([
        'title_and_abstract.search:"medical image segmentation"',
        "institutions.country_code:fr",
        "institutions.type:company",
        "from_publication_date:2023-01-01",
    ]),
    "sort": "publication_date:desc",
    "per_page": 15,
    "select": "title,publication_date,authorships",
}

response = requests.get(URL, params=params, headers=HEADERS, timeout=30)
response.raise_for_status()
data = response.json()

print(f"Papers with a French lab and a company: {data['meta']['count']}\n")
for work in data["results"]:
    companies = set()
    french_researchers = []

    for authorship in work["authorships"]:
        name = authorship["author"]["display_name"]
        for inst in authorship["institutions"]:
            if inst.get("type") == "company":
                companies.add(f"{inst['display_name']} ({inst.get('country_code')})")

        french_labs = [
            inst["display_name"]
            for inst in authorship["institutions"]
            if inst.get("country_code") == "FR" and inst.get("type") != "company"
        ]
        if french_labs:
            french_researchers.append(f"{name} - {', '.join(french_labs)}")

    print(f"📄 {work['title']} ({work['publication_date']})")
    for company in sorted(companies):
        print(f"   🏢 {company}")
    for researcher in french_researchers:
        print(f"   👤 {researcher}")
    print()
