import csv
import requests 
from bs4 import BeautifulSoup

def scrape_lagest_companies():
    url = 'https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue'

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error Fetching the web page: {e}")
        return
    soup = BeautifulSoup(response.text, 'html.parser')

    table = soup.find('table', {'class': 'wikitable'})
    if not table:
        print("Could not find the table in the webpage")
        return 

    rows = table.findall('tr')
    data = []

    for row in rows[1:]:
        cells = row.findall(['td','th'])
        cell_data = [cell.get_text(strip=True) for cell in cells]
        if len(cell_data) >= 7:
            rank = cell_data[0]
            company = cell_data[1]
            industry = cell_data[2]
            revenue = cell_data[3]
            profit = cell_data[4]
            employees = cell_data[5]
            country = cell_data[6]

            data.append([rank, company, country, industry, revenue, profit, employees])

    output_filename = 'largest_companies_row.csv'
    try:
        with open(output_filename, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Rank', 'Company', 'Country', 'Industry', 'Revenue', 'Profit', 'Employees'])
            print(f"Successfully scraped {len(data)} companies and saved to {output_filename}.")
    except Exception as e:
        print(f"Error saving to CSV: {e}")

if __name__ == "__main__":
    scrape_lagest_companies()