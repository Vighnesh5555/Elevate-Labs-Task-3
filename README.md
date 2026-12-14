# Task 3: Web Scraper for News Headlines

## Project Overview
This project is part of the Elevate Labs Python Developer Internship.

The objective of this task is to develop a Python web scraper that automatically collects top news headlines from a public news website and saves them into a text file.

## Objective
To automate the collection of news headlines using Python libraries such as Requests and BeautifulSoup.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- HTML Parsing
- VS Code

## Python Libraries
- `requests` – Used to send HTTP requests and fetch website content.
- `beautifulsoup4` – Used to parse HTML and extract news headlines.

## Project Implementation
1. Imported the Requests and BeautifulSoup libraries.
2. Used an HTTP GET request to fetch the news website content.
3. Added browser headers to the request.
4. Parsed the HTML content using BeautifulSoup.
5. Extracted headlines from HTML heading tags.
6. Removed duplicate headlines.
7. Saved the extracted headlines into `headlines.txt`.
8. Displayed the total number of headlines in the terminal.

## Output
The program successfully scraped 24 news headlines.

The extracted headlines were saved in `headlines.txt`.

## Project Files
- `news_scraper.py` – Main Python web scraping program.
- `headlines.txt` – Contains the extracted news headlines.
- `README.md` – Project documentation.
- `screenshot/` – Contains project screenshots.

## How to Run the Project

1. Install the required packages:

   ```bash
   pip install requests beautifulsoup4
   ```

2. Run the Python program:

   ```bash
   python news_scraper.py
   ```

3. Check `headlines.txt` for the extracted headlines.

## Concepts Learned
- HTTP GET Requests
- Web Scraping
- HTML Parsing
- BeautifulSoup
- Exception Handling
- File Handling
- Python Libraries

## Conclusion
This project helped me understand how to collect information from public websites using Python. I learned how to fetch HTML content, parse it using BeautifulSoup, extract news headlines, and store the results in a text file.

**Internship:** Elevate Labs – Python Developer Internship  
**Task:** Task 3 – Web Scraper for News Headlines
