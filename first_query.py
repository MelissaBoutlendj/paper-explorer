import os

import requests
from dotenv import load_dotenv

# 1. Read the secret key from the .env file
load_dotenv()
API_KEY = os.getenv("OPENALEX_API_KEY")
if not API_KEY:
    raise SystemExit("OPENALEX_API_KEY is missing: check your .env file")

# 2. Describe what we are looking for
URL = "https://api.openalex.org/works"
params = {
    "filter": ",".join([
        'title_and_abstract.search:"medical image segmentation"',
        "institutions.country_code:fr",
        "from_publication_date:2024-01-01",
    ]),
    "sort": "cited_by_count:desc",
    "per_page": 10,
    "select": "title,publication_year,cited_by_count,authorships",
}

# 3. Call the API
response = requests.get(URL, params=params, headers={"Authorization": f"Bearer {API_KEY}"}, timeout=30)
response.raise_for_status()
data = response.json()

# 4. Display only the authors based in France
print(f"Papers found: {data['meta']['count']}\n")
for work in data["results"]:
    print(f"📄 {work['title']} ({work['publication_year']}) - cited {work['cited_by_count']} times")
    for authorship in work["authorships"]:
        french_institutions = [
            inst["display_name"]
            for inst in authorship["institutions"]
            if inst.get("country_code") == "FR"
        ]
        if french_institutions:
            name = authorship["author"]["display_name"]
            print(f"   👤 {name} - {', '.join(french_institutions)}")
    print()
