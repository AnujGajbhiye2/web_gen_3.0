import cloudscraper
from bs4 import BeautifulSoup
from crewai.tools import tool
import os

class ThemeForestTools:

    @tool("Scrape Theme Names")
    def scrape_theme_names(url: str):
        """
        Scrapes theme titles from a ThemeForest search result URL.
        Uses cloudscraper to bypass 403/Bot protections.
        """
        # Create a scraper instance that mimics a real browser (Chrome)
        scraper = cloudscraper.create_scraper(
            browser={
                'browser': 'chrome',
                'platform': 'windows',
                'desktop': True
            }
        )

        try:
            print(f"🕷️ Attempting to scrape: {url} ...")
            response = scraper.get(url)
            
            if response.status_code != 200:
                return f"Error: Failed to fetch page. Status Code: {response.status_code}"

            soup = BeautifulSoup(response.text, 'html.parser')
            
            themes = []
            
            # Primary Target: The specific class you identified
            # We use select() for CSS selectors which is more robust
            elements = soup.select('.shared-item_cards-item_name_component__itemNameLink')
            
            # Fallback 1: Heading tags (common in TF listings)
            if not elements:
                elements = soup.select('h3 a')

            # Keywords to exclude (case-insensitive)
            exclude_keywords = ['wordpress', 'joomla', 'cms', 'wp theme', 'woocommerce', 'drupal', 'magento']
            
            for el in elements:
                text = el.get_text(strip=True)
                # Filter out garbage or empty strings
                if text and len(text) > 3:
                    # Check if theme contains any excluded keywords
                    text_lower = text.lower()
                    if not any(keyword in text_lower for keyword in exclude_keywords):
                        themes.append(text)

            # Deduplicate list
            themes = list(set(themes))
            
            count = len(themes)
            print(f"✅ Found {count} themes (after filtering out WordPress/Joomla/CMS themes).")
            
            return "\n".join(themes)

        except Exception as e:
            return f"Error scraping ThemeForest: {str(e)}"

    @tool("Save Themes to File")
    def save_themes_to_file(themes: str, file_path: str = "data/theme_repository.txt"):
        """
        Saves a list of theme names to a file, merging with existing themes if the file already exists.
        Input should be a string with theme names, one per line.
        The file path should be relative to the project root.
        Automatically filters out WordPress, Joomla, CMS, and related themes.
        Removes duplicates when merging with existing themes.
        """
        try:
            # Additional filtering in case any CMS themes slipped through
            exclude_keywords = ['wordpress', 'joomla', 'cms', 'wp theme', 'woocommerce', 'drupal', 'magento']
            
            # Split themes into lines and filter
            theme_lines = [line.strip() for line in themes.strip().split('\n') if line.strip()]
            filtered_themes = []
            
            for theme in theme_lines:
                theme_lower = theme.lower()
                if not any(keyword in theme_lower for keyword in exclude_keywords):
                    filtered_themes.append(theme)
            
            # Read existing themes from file if it exists
            existing_themes = set()
            if os.path.exists(file_path):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        existing_lines = [line.strip() for line in f.readlines() if line.strip()]
                        # Filter existing themes for CMS keywords too
                        for existing_theme in existing_lines:
                            existing_lower = existing_theme.lower()
                            if not any(keyword in existing_lower for keyword in exclude_keywords):
                                existing_themes.add(existing_theme)
                except Exception:
                    pass  # If we can't read the file, just continue with new themes
            
            # Merge: combine existing and new themes, then deduplicate
            all_themes = existing_themes.union(set(filtered_themes))
            
            # Ensure the directory exists
            dir_path = os.path.dirname(file_path)
            if dir_path:  # Only create directory if there's a directory path
                os.makedirs(dir_path, exist_ok=True)
            
            # Write merged themes to file (sorted for consistency)
            themes_content = "\n".join(sorted(all_themes))
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(themes_content)
            
            new_count = len(filtered_themes)
            existing_count = len(existing_themes)
            total_count = len(all_themes)
            added_count = total_count - existing_count
            
            return f"Successfully saved {total_count} themes to {file_path} ({added_count} new themes added, {existing_count} existing themes preserved, WordPress/Joomla/CMS themes excluded)"
        except Exception as e:
            return f"Error saving themes to file: {str(e)}"