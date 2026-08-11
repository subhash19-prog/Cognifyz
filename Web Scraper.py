import requests
from bs4 import BeautifulSoup
import json
def scrape_quotes(url: str) -> list[dict]:
    """
    Scrapes quotes, authors, and tags from the given URL.
    """
    headers = {
        'User-Agent': 'Python/BeautifulSoup Scraper (Learning Project)'
    }
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print(f"Failed to retrieve page. Status code: {response.status_code}")
        return []
    soup = BeautifulSoup(response.text, 'html.parser')
    
    scraped_data = []
    quote_blocks = soup.find_all('div', class_='quote')
    for block in quote_blocks:
        text_element = block.find('span', class_='text')
        quote_text = text_element.text.strip() if text_element else "No text found"
        author_element = block.find('small', class_='author')
        author_name = author_element.text.strip() if author_element else "Unknown"
        tag_elements = block.find_all('a', class_='tag')
        tags = [tag.text.strip() for tag in tag_elements]
        scraped_data.append({
            'quote': quote_text,
            'author': author_name,
            'tags': tags
        })
        
    return scraped_data
if __name__ == "__main__":
    target_url = "http://quotes.toscrape.com/"
    print(f"Scraping data from: {target_url}...\n")    
    results = scrape_quotes(target_url)
    if results:
        print(json.dumps(results[:3], indent=4))
        print(f"\nSuccessfully scraped {len(results)} quotes from the page.")