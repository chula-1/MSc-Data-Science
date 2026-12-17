import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime, timezone
from pathlib import Path

# Define the target website and keyword
url = "https://en.wikipedia.org/wiki/Data_scientist"
keyword = "Data Scientist"

headers = {
    "User-Agent": "UniversityWebScrapingStudy/1.0 (educational activity)"
}

try:
    # Retrieve website content
    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )
    response.raise_for_status()

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract paragraphs from the article
    article = soup.select_one("#mw-content-text")

    if article is None:
        article = soup

    paragraphs = article.find_all("p")

    results = []

    # Filter content using the keyword
    for paragraph in paragraphs:
        text = paragraph.get_text(" ", strip=True)

        if keyword.lower() in text.lower():
            results.append(text)

    # Structure the extracted information
    data = {
        "keyword": keyword,
        "source": response.url,
        "date_extracted": datetime.now(timezone.utc).isoformat(),
        "total_results": len(results),
        "results": results
    }

    # Export the results to JSON
    output_file = Path(__file__).parent / "data_scientist_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Web scraping completed successfully.")
    print(f"Keyword: {keyword}")
    print(f"Total results extracted: {len(results)}")
    print(f"Results saved to: {output_file.name}")

except requests.exceptions.RequestException as error:
    print(f"Error retrieving website: {error}")