from playwright.sync_api import sync_playwright
import time

print("Browser Automation Practice: START")

def main():
    with sync_playwright() as p:
        # Launch a new browser. 'headless=False' means you'll see
        # the browser window pop up, which is great for learning.
        browser = p.chromium.launch(headless=False, slow_mo=500)
        
        # Create a new "page" (like a new tab)
        page = browser.new_page()
        
        # --- Task 1: Go to a website ---
        print("\n[Step 1] Navigating to http://quotes.toscrape.com")
        page.goto("http://quotes.toscrape.com")
        
        # --- Task 2: Take a screenshot ---
        print("[Step 2] Taking a screenshot...")
        page.screenshot(path="quotes_page.png")
        print("Screenshot saved as 'quotes_page.png'!")

        # --- Task 3: Scrape a piece of data ---
        # Find the text of the *first* quote on the page
        print("[Step 3] Scraping the first quote...")
        first_quote = page.query_selector(".text").inner_text()
        print(f"\nFIRST QUOTE: '{first_quote}'")
        
        # Keep the browser open for 3 seconds to watch
        time.sleep(3)
        
        # Close the browser
        browser.close()

if __name__ == "__main__":
    main()
    print("\nBrowser Automation Practice: COMPLETE")