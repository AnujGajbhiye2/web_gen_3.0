from departments.research.collector import ThemeCollector
import sys

def main():
    # Allow user to pass a search term, e.g., "python scrape_themes.py react"
    term = "nextjs"
    if len(sys.argv) > 1:
        term = sys.argv[1]

    print(f"\n🕷️ STARTING SCRAPER FOR: {term.upper()}\n" + "="*40)
    
    collector = ThemeCollector()
    result = collector.run_collection(search_term=term)
    
    print("\n" + "="*40)
    print("✅ COLLECTION COMPLETE")
    print(f"Check data/theme_repository.txt for results.")

if __name__ == "__main__":
    main()