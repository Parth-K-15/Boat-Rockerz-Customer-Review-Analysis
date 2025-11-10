"""
Flipkart Review Scraper for boAt Rockerz 450
Phase 1: Data Acquisition

This script scrapes customer reviews from Flipkart product page.
Target: Minimum 400 unique review comments
Product: boAt Rockerz 450 Bluetooth Headphones
"""

import requests
from bs4 import BeautifulSoup
import json
import csv
import time
import random
import re
from datetime import datetime
import os

class FlipkartReviewScraper:
    def __init__(self, base_url, output_dir='raw_data'):
        """
        Initialize the scraper with base URL and output directory
        
        Args:
            base_url (str): Base URL of the product review page
            output_dir (str): Directory to save scraped data
        """
        self.base_url = base_url
        self.output_dir = output_dir
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        self.reviews = []
        
        # Create output directory if it doesn't exist
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def get_page_content(self, url):
        """
        Fetch the HTML content of a page
        
        Args:
            url (str): URL to fetch
            
        Returns:
            BeautifulSoup object or None if failed
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except requests.exceptions.RequestException as e:
            print(f"Error fetching page: {e}")
            return None
    
    def extract_reviews_from_page(self, soup):
        """
        Extract review information from a single page
        
        Args:
            soup (BeautifulSoup): Parsed HTML content
            
        Returns:
            list: List of review dictionaries
        """
        page_reviews = []
        
        # Find all review containers (Flipkart structure may vary)
        # Common selectors for Flipkart reviews
        review_containers = soup.find_all('div', {'class': ['col', '_2wzgFH']}) or \
                           soup.find_all('div', {'class': 'col _2wzgFH K0kLPL'}) or \
                           soup.find_all('div', class_=lambda x: x and '_1AtVbE' in str(x))
        
        print(f"Found {len(review_containers)} review containers on this page")
        
        for container in review_containers:
            try:
                review_data = {}
                
                # Extract rating
                rating_div = container.find('div', class_=lambda x: x and '_3LWZlK' in str(x)) or \
                            container.find('div', class_=lambda x: x and 'hGSR34' in str(x))
                if rating_div:
                    rating_text = rating_div.text.strip()
                    try:
                        review_data['rating'] = float(rating_text.split()[0])
                    except:
                        review_data['rating'] = rating_text
                else:
                    review_data['rating'] = None
                
                # Extract review title
                title = container.find('p', class_=lambda x: x and '_2-N8zT' in str(x))
                review_data['title'] = title.text.strip() if title else ""
                
                # Extract review text (main comment) - Multiple strategies
                review_data['comment'] = ""
                
                # Strategy 1: Look for specific review text div
                review_text_div = container.find('div', class_=lambda x: x and 't-ZTKy' in str(x))
                if review_text_div:
                    # Preserve line breaks by using get_text with separator
                    review_data['comment'] = review_text_div.get_text(separator='\n', strip=True)
                
                # Strategy 2: Look for div with ZmyHeo class (common in Flipkart)
                if not review_data['comment']:
                    review_text_div = container.find('div', class_='ZmyHeo')
                    if review_text_div:
                        review_data['comment'] = review_text_div.get_text(separator='\n', strip=True)
                
                # Strategy 3: Look for div containing longer text
                if not review_data['comment']:
                    all_divs = container.find_all('div')
                    for div in all_divs:
                        text = div.get_text(separator='\n', strip=True)
                        # Look for divs with substantial text that's not just rating/title
                        if len(text) > 30 and text != review_data.get('title', ''):
                            # Avoid divs that are just metadata
                            if not any(meta in text.lower() for meta in ['certified buyer', 'helpful', 'report abuse']):
                                review_data['comment'] = text
                                break
                
                # Clean up the comment text
                if review_data['comment']:
                    # Remove "READ MORE" and variations
                    review_data['comment'] = review_data['comment'].replace('READ MORE', '').replace('...READ MORE', '').strip()
                    # Remove multiple consecutive newlines
                    import re
                    review_data['comment'] = re.sub(r'\n\s*\n', '\n', review_data['comment'])
                    # Remove trailing dots before where READ MORE was
                    review_data['comment'] = re.sub(r'\.\.\.$', '', review_data['comment']).strip()
                
                # Extract reviewer name
                name_tag = container.find('p', class_=lambda x: x and '_2sc7ZR' in str(x))
                review_data['reviewer_name'] = name_tag.text.strip() if name_tag else "Anonymous"
                
                # Extract review date
                date_tags = container.find_all('p', class_=lambda x: x and '_2sc7ZR' in str(x))
                if len(date_tags) > 1:
                    review_data['review_date'] = date_tags[-1].text.strip()
                else:
                    review_data['review_date'] = ""
                
                # Extract helpful votes
                helpful_div = container.find('div', class_=lambda x: x and '_1_BQL8' in str(x))
                review_data['helpful_votes'] = helpful_div.text.strip() if helpful_div else "0"
                
                # Only add if we have a comment
                if review_data.get('comment') and len(review_data['comment']) > 10:
                    # Additional cleaning
                    comment = review_data['comment']
                    
                    # Remove "READ MORE" variations more thoroughly
                    comment = re.sub(r'\.{3,}READ MORE.*$', '', comment, flags=re.IGNORECASE)
                    comment = re.sub(r'READ MORE.*$', '', comment, flags=re.IGNORECASE)
                    comment = re.sub(r'\.{3,}$', '', comment)  # Remove trailing dots
                    
                    # Clean up whitespace while preserving intentional line breaks
                    comment = comment.strip()
                    
                    # Skip if comment is too short after cleaning
                    if len(comment) > 10:
                        review_data['comment'] = comment
                        review_data['scrape_timestamp'] = datetime.now().isoformat()
                        page_reviews.append(review_data)
                    
            except Exception as e:
                print(f"Error extracting review: {e}")
                continue
        
        return page_reviews
    
    def scrape_reviews(self, max_pages=100, min_reviews=400):
        """
        Scrape reviews from multiple pages
        
        Args:
            max_pages (int): Maximum number of pages to scrape
            min_reviews (int): Minimum number of reviews to collect
            
        Returns:
            list: All scraped reviews
        """
        print(f"Starting to scrape reviews...")
        print(f"Target: Minimum {min_reviews} reviews")
        print(f"Maximum pages: {max_pages}\n")
        
        page_num = 1
        unique_count_before = 0
        
        while page_num <= max_pages:
            # Construct page URL
            if page_num == 1:
                url = self.base_url
            else:
                # Flipkart pagination format
                if '?' in self.base_url:
                    url = f"{self.base_url}&page={page_num}"
                else:
                    url = f"{self.base_url}?page={page_num}"
            
            print(f"Scraping page {page_num}... (Total reviews so far: {len(self.reviews)})")
            
            # Fetch page content
            soup = self.get_page_content(url)
            
            if not soup:
                print(f"Failed to fetch page {page_num}. Stopping.")
                break
            
            # Extract reviews
            page_reviews = self.extract_reviews_from_page(soup)
            
            if not page_reviews:
                print(f"No reviews found on page {page_num}. Trying alternative method...")
                # Try alternative extraction method
                page_reviews = self.extract_reviews_alternative(soup)
                
                if not page_reviews:
                    print(f"Still no reviews found. Stopping.")
                    break
            
            # Add to main list
            self.reviews.extend(page_reviews)
            print(f"Extracted {len(page_reviews)} reviews from page {page_num}")
            
            # Check if we have enough unique reviews
            unique_reviews = self.remove_duplicates()
            unique_count = len(unique_reviews)
            
            if unique_count >= min_reviews:
                print(f"\n✓ Target reached! Collected {unique_count} unique reviews")
                self.reviews = unique_reviews
                break
            
            # If no new unique reviews in last 5 pages, stop
            if page_num % 5 == 0:
                if unique_count == unique_count_before:
                    print(f"\nNo new unique reviews in last 5 pages. Stopping.")
                    self.reviews = unique_reviews
                    break
                unique_count_before = unique_count
            
            page_num += 1
            
            # Be polite - random delay between requests
            time.sleep(random.uniform(2, 4))
        
        # Remove duplicates based on comment text
        unique_reviews = self.remove_duplicates()
        self.reviews = unique_reviews
        
        print(f"\n{'='*60}")
        print(f"Scraping completed!")
        print(f"Total unique reviews collected: {len(self.reviews)}")
        print(f"{'='*60}\n")
        
        return self.reviews
    
    def extract_reviews_alternative(self, soup):
        """
        Alternative method to extract reviews using different selectors
        
        Args:
            soup (BeautifulSoup): Parsed HTML content
            
        Returns:
            list: List of review dictionaries
        """
        page_reviews = []
        
        # Try finding reviews by looking for rating elements
        all_divs = soup.find_all('div')
        
        for div in all_divs:
            # Look for divs that might contain reviews
            text = div.get_text(strip=True)
            if len(text) > 50 and len(text) < 1000:  # Reasonable review length
                # Check if it contains rating-like text
                if any(str(i) in text[:20] for i in range(1, 6)):
                    review_data = {
                        'rating': None,
                        'title': '',
                        'comment': text,
                        'reviewer_name': 'Anonymous',
                        'review_date': '',
                        'helpful_votes': '0',
                        'scrape_timestamp': datetime.now().isoformat()
                    }
                    page_reviews.append(review_data)
        
        return page_reviews[:20]  # Limit to avoid too many false positives
    
    def remove_duplicates(self):
        """
        Remove duplicate reviews based on comment text
        
        Returns:
            list: Unique reviews
        """
        seen_comments = set()
        unique_reviews = []
        
        for review in self.reviews:
            comment = review.get('comment', '').strip()
            if comment and comment not in seen_comments:
                seen_comments.add(comment)
                unique_reviews.append(review)
        
        removed = len(self.reviews) - len(unique_reviews)
        if removed > 0:
            print(f"Removed {removed} duplicate reviews")
        
        return unique_reviews
    
    def save_to_json(self, filename='boat_rockerz_reviews.json'):
        """
        Save reviews to JSON file
        
        Args:
            filename (str): Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.reviews, f, ensure_ascii=False, indent=2)
        
        print(f"Reviews saved to {filepath}")
    
    def save_to_csv(self, filename='boat_rockerz_reviews.csv'):
        """
        Save reviews to CSV file
        
        Args:
            filename (str): Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        
        if not self.reviews:
            print("No reviews to save!")
            return
        
        # Get all unique keys
        fieldnames = list(self.reviews[0].keys())
        
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.reviews)
            
            print(f"Reviews saved to {filepath}")
        except PermissionError:
            # Try alternative filename if file is locked
            alt_filepath = os.path.join(self.output_dir, f"boat_rockerz_reviews_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
            try:
                with open(alt_filepath, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(self.reviews)
                
                print(f"Reviews saved to {alt_filepath} (original file was locked)")
            except Exception as e:
                print(f"Error saving CSV: {e}")
    
    def generate_report(self):
        """
        Generate a summary report of the scraped data
        """
        if not self.reviews:
            print("No reviews to report!")
            return
        
        print("\n" + "="*60)
        print("SCRAPING REPORT")
        print("="*60)
        print(f"Product: boAt Rockerz 450")
        print(f"Total Reviews Scraped: {len(self.reviews)}")
        print(f"Scraping Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Rating distribution
        ratings = [r.get('rating') for r in self.reviews if r.get('rating') and isinstance(r.get('rating'), (int, float))]
        if ratings:
            print(f"\nRating Distribution:")
            print(f"  Average Rating: {sum(ratings)/len(ratings):.2f}")
            print(f"  Ratings Collected: {len(ratings)}")
        
        # Comment length stats
        comment_lengths = [len(r.get('comment', '')) for r in self.reviews]
        if comment_lengths:
            print(f"\nComment Length Statistics:")
            print(f"  Average Length: {sum(comment_lengths)/len(comment_lengths):.0f} characters")
            print(f"  Shortest: {min(comment_lengths)} characters")
            print(f"  Longest: {max(comment_lengths)} characters")
        
        print("="*60 + "\n")


def main():
    """
    Main function to run the scraper
    """
    # Product URL
    product_url = "https://www.flipkart.com/boat-rockerz-450-40mm-drivers-15h-battery-stream-ad-free-music-via-app-bluetooth/product-reviews/itmb3a87c939ee82?pid=ACCFQKK85DSZSDHC&lid=LSTACCFQKK85DSZSDHCFEJLYY&marketplace=FLIPKART"
    
    # Initialize scraper
    scraper = FlipkartReviewScraper(product_url, output_dir='raw_data')
    
    # Scrape reviews
    reviews = scraper.scrape_reviews(max_pages=100, min_reviews=400)
    
    # Save in both formats
    scraper.save_to_json()
    scraper.save_to_csv()
    
    # Generate report
    scraper.generate_report()
    
    print("\nPhase 1 - Data Acquisition: Review Extraction COMPLETED ✓")
    print("Next steps:")
    print("  1. Verify the scraped data in raw_data folder")
    print("  2. Proceed with language identification and translation")
    print("  3. Continue with data cleaning and normalization")


if __name__ == "__main__":
    main()
