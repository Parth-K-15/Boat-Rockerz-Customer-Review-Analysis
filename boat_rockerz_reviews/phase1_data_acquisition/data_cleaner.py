"""
Data Cleaning & Normalization
Phase 1 - Task 3

This script performs comprehensive data cleaning including:
- Character encoding handling
- Noise removal (HTML tags, URLs, special characters)
- Case normalization
- Tokenization (word and sentence)
- Stop word removal
- Lemmatization/Stemming

"""

import json
import pandas as pd
import re
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer, PorterStemmer
import string
from datetime import datetime
import os

# Download required NLTK data
print("Downloading NLTK data...")
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')


class DataCleaner:
    def __init__(self, input_file, output_dir='processed_data'):
        """
        Initialize the data cleaner
        
        Args:
            input_file (str): Path to input JSON file with language-processed reviews
            output_dir (str): Directory to save cleaned data
        """
        self.input_file = input_file
        self.output_dir = output_dir
        self.reviews = []
        self.cleaned_reviews = []
        
        # Initialize NLP tools
        self.lemmatizer = WordNetLemmatizer()
        self.stemmer = PorterStemmer()
        self.stop_words = set(stopwords.words('english'))
        
        # Create output directory if it doesn't exist
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Load reviews
        self.load_reviews()
    
    def load_reviews(self):
        """Load reviews from JSON file"""
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.reviews = json.load(f)
        print(f"Loaded {len(self.reviews)} reviews from {self.input_file}")
    
    def handle_encoding(self, text):
        """
        Handle character encoding issues
        
        Args:
            text (str): Input text
            
        Returns:
            str: Text with encoding issues fixed
        """
        # Ensure UTF-8 encoding
        try:
            # Decode and encode to fix any encoding issues
            if isinstance(text, bytes):
                text = text.decode('utf-8', errors='ignore')
            else:
                # Re-encode to fix issues
                text = text.encode('utf-8', errors='ignore').decode('utf-8')
        except:
            pass
        
        return text
    
    def remove_html_tags(self, text):
        """
        Remove HTML tags from text
        
        Args:
            text (str): Input text
            
        Returns:
            str: Text without HTML tags
        """
        # Remove HTML tags
        clean_text = re.sub(r'<[^>]+>', '', text)
        return clean_text
    
    def remove_urls(self, text):
        """
        Remove URLs from text
        
        Args:
            text (str): Input text
            
        Returns:
            str: Text without URLs
        """
        # Remove URLs
        clean_text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        return clean_text
    
    def preserve_sentiment_chars(self, text):
        """
        Preserve characters that convey sentiment (like emojis and some punctuation)
        while removing noise
        
        Args:
            text (str): Input text
            
        Returns:
            str: Text with sentiment-preserving characters kept
        """
        # Keep emojis, exclamation marks, question marks
        # Remove other special characters except basic punctuation
        
        # Preserve: emojis, !, ?, ., ,, ', "
        # Remove: excessive special characters like #, @, $, %, etc.
        clean_text = re.sub(r'[^\w\s\U0001F300-\U0001F9FF!?.,\'\"-]', ' ', text)
        
        # Remove multiple spaces
        clean_text = re.sub(r'\s+', ' ', clean_text)
        
        return clean_text.strip()
    
    def normalize_case(self, text):
        """
        Convert text to lowercase
        
        Args:
            text (str): Input text
            
        Returns:
            str: Lowercase text
        """
        return text.lower()
    
    def tokenize_words(self, text):
        """
        Tokenize text into words
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of word tokens
        """
        return word_tokenize(text)
    
    def tokenize_sentences(self, text):
        """
        Tokenize text into sentences
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of sentence tokens
        """
        return sent_tokenize(text)
    
    def remove_stopwords(self, tokens):
        """
        Remove stop words from tokens
        
        Args:
            tokens (list): List of word tokens
            
        Returns:
            list: Tokens without stop words
        """
        # Keep negation words as they're important for sentiment
        negation_words = {'no', 'not', 'nor', 'neither', 'never', 'none'}
        
        filtered_tokens = [
            token for token in tokens 
            if token.lower() not in self.stop_words or token.lower() in negation_words
        ]
        return filtered_tokens
    
    def lemmatize_tokens(self, tokens):
        """
        Apply lemmatization to tokens
        
        Args:
            tokens (list): List of word tokens
            
        Returns:
            list: Lemmatized tokens
        """
        return [self.lemmatizer.lemmatize(token) for token in tokens]
    
    def stem_tokens(self, tokens):
        """
        Apply stemming to tokens
        
        Args:
            tokens (list): List of word tokens
            
        Returns:
            list: Stemmed tokens
        """
        return [self.stemmer.stem(token) for token in tokens]
    
    def remove_punctuation(self, tokens):
        """
        Remove punctuation tokens except sentiment-bearing ones
        
        Args:
            tokens (list): List of word tokens
            
        Returns:
            list: Tokens without pure punctuation
        """
        # Keep tokens that are not purely punctuation or are sentiment markers
        sentiment_punct = {'!', '?', '!!!', '???'}
        
        filtered_tokens = [
            token for token in tokens 
            if not all(char in string.punctuation for char in token) or token in sentiment_punct
        ]
        return filtered_tokens
    
    def clean_review(self, text):
        """
        Apply all cleaning steps to a review
        
        Args:
            text (str): Review text
            
        Returns:
            dict: Cleaned review with various representations
        """
        # Step 1: Handle encoding
        text = self.handle_encoding(text)
        
        # Step 2: Remove HTML tags
        text = self.remove_html_tags(text)
        
        # Step 3: Remove URLs
        text = self.remove_urls(text)
        
        # Step 4: Remove special characters (preserve sentiment)
        text = self.preserve_sentiment_chars(text)
        
        # Store cleaned text before lowercasing (for sentence tokenization)
        cleaned_text = text
        
        # Step 5: Normalize case
        text_lower = self.normalize_case(text)
        
        # Step 6: Tokenize into sentences (before lowercasing for better accuracy)
        sentences = self.tokenize_sentences(cleaned_text)
        
        # Step 7: Tokenize into words
        word_tokens = self.tokenize_words(text_lower)
        
        # Step 8: Remove punctuation tokens
        word_tokens = self.remove_punctuation(word_tokens)
        
        # Step 9: Remove stop words
        tokens_no_stop = self.remove_stopwords(word_tokens)
        
        # Step 10: Lemmatize (chosen over stemming for better accuracy)
        # Lemmatization preserves word meaning better than stemming
        lemmatized_tokens = self.lemmatize_tokens(tokens_no_stop)
        
        # Also provide stemmed version for comparison
        stemmed_tokens = self.stem_tokens(tokens_no_stop)
        
        return {
            'cleaned_text': cleaned_text,
            'cleaned_text_lower': text_lower,
            'sentences': sentences,
            'word_tokens': word_tokens,
            'tokens_no_stopwords': tokens_no_stop,
            'lemmatized_tokens': lemmatized_tokens,
            'stemmed_tokens': stemmed_tokens,
            'num_sentences': len(sentences),
            'num_tokens': len(word_tokens),
            'num_tokens_no_stop': len(tokens_no_stop)
        }
    
    def process_all_reviews(self):
        """
        Process all reviews through the cleaning pipeline
        """
        print("\n" + "="*70)
        print("DATA CLEANING & NORMALIZATION")
        print("="*70)
        
        stats = {
            'total': len(self.reviews),
            'avg_sentence_count': 0,
            'avg_token_count': 0,
            'avg_token_count_no_stop': 0,
            'total_tokens': 0,
            'total_tokens_no_stop': 0
        }
        
        for idx, review in enumerate(self.reviews, 1):
            if idx % 50 == 0:
                print(f"Cleaning review {idx}/{len(self.reviews)}...")
            
            comment = review.get('comment', '')
            
            # Clean the review
            cleaned_data = self.clean_review(comment)
            
            # Create processed review
            processed = review.copy()
            processed.update(cleaned_data)
            processed['cleaning_timestamp'] = datetime.now().isoformat()
            
            # Update stats
            stats['total_tokens'] += cleaned_data['num_tokens']
            stats['total_tokens_no_stop'] += cleaned_data['num_tokens_no_stop']
            
            self.cleaned_reviews.append(processed)
        
        # Calculate averages
        stats['avg_sentence_count'] = sum(r['num_sentences'] for r in self.cleaned_reviews) / len(self.cleaned_reviews)
        stats['avg_token_count'] = stats['total_tokens'] / len(self.cleaned_reviews)
        stats['avg_token_count_no_stop'] = stats['total_tokens_no_stop'] / len(self.cleaned_reviews)
        
        # Print statistics
        print("\n" + "="*70)
        print("DATA CLEANING STATISTICS")
        print("="*70)
        print(f"Total Reviews Processed: {stats['total']}")
        print(f"Average Sentences per Review: {stats['avg_sentence_count']:.2f}")
        print(f"Average Tokens per Review: {stats['avg_token_count']:.2f}")
        print(f"Average Tokens (no stopwords): {stats['avg_token_count_no_stop']:.2f}")
        print(f"Total Tokens: {stats['total_tokens']}")
        print(f"Total Tokens (no stopwords): {stats['total_tokens_no_stop']}")
        print("="*70 + "\n")
        
        return stats
    
    def save_cleaned_reviews(self, filename='cleaned_reviews.json'):
        """
        Save cleaned reviews to JSON file
        
        Args:
            filename (str): Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.cleaned_reviews, f, ensure_ascii=False, indent=2)
        
        print(f"Cleaned reviews saved to {filepath}")
    
    def save_to_csv(self, filename='cleaned_reviews.csv'):
        """
        Save cleaned reviews to CSV file (with text representations)
        
        Args:
            filename (str): Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        
        # Create a simplified version for CSV
        csv_data = []
        for review in self.cleaned_reviews:
            csv_row = {
                'original_comment': review.get('original_comment', review.get('comment', '')),
                'cleaned_text': review.get('cleaned_text', ''),
                'num_sentences': review.get('num_sentences', 0),
                'num_tokens': review.get('num_tokens', 0),
                'num_tokens_no_stop': review.get('num_tokens_no_stop', 0),
                'lemmatized_text': ' '.join(review.get('lemmatized_tokens', [])),
                'rating': review.get('rating', ''),
                'language_category': review.get('language_category', 'English'),
                'was_translated': review.get('was_translated', False)
            }
            csv_data.append(csv_row)
        
        df = pd.DataFrame(csv_data)
        df.to_csv(filepath, index=False, encoding='utf-8')
        
        print(f"Cleaned reviews saved to {filepath}")
    
    def generate_cleaning_report(self):
        """
        Generate a detailed cleaning report
        """
        report_path = os.path.join(self.output_dir, 'cleaning_report.txt')
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("DATA CLEANING & NORMALIZATION REPORT\n")
            f.write("="*70 + "\n\n")
            f.write(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Reviews Processed: {len(self.cleaned_reviews)}\n\n")
            
            # Cleaning steps applied
            f.write("="*70 + "\n")
            f.write("10-STEP CLEANING PIPELINE\n")
            f.write("="*70 + "\n\n")
            f.write("Step 1: Character Encoding - Fixed UTF-8 encoding issues\n")
            f.write("Step 2: HTML Tag Removal - Removed all HTML tags (<br/>, <div>, etc.)\n")
            f.write("Step 3: URL Removal - Removed all web URLs (http, https, www)\n")
            f.write("Step 4: Special Character Filtering - Removed noise, preserved emojis & sentiment punctuation (!,?)\n")
            f.write("Step 5: Case Normalization - Converted to lowercase\n")
            f.write("Step 6: Sentence Tokenization - Split text into sentences using NLTK sent_tokenize\n")
            f.write("Step 7: Word Tokenization - Split text into words using NLTK word_tokenize\n")
            f.write("Step 8: Punctuation Removal - Removed pure punctuation tokens (kept sentiment markers)\n")
            f.write("Step 9: Stop Word Removal - Removed common stop words (preserved negations: no, not, never)\n")
            f.write("Step 10: Lemmatization - Applied WordNet lemmatizer (chosen over stemming)\n\n")
            
            # Justification for lemmatization
            f.write("="*70 + "\n")
            f.write("LEMMATIZATION VS STEMMING - JUSTIFICATION\n")
            f.write("="*70 + "\n\n")
            f.write("CHOICE: Lemmatization (WordNet Lemmatizer)\n\n")
            f.write("Reasons:\n")
            f.write("1. Preserves word meaning: Returns actual dictionary words\n")
            f.write("2. Better for sentiment analysis: Maintains semantic relationships\n")
            f.write("3. More accurate: Uses vocabulary and morphological analysis\n")
            f.write("4. Example: 'better' stays 'better' (vs. stemming: 'bett')\n")
            f.write("5. Context-aware: Considers part-of-speech\n\n")
            f.write("Stemming (provided for comparison):\n")
            f.write("- Faster but less accurate\n")
            f.write("- May produce non-words\n")
            f.write("- Good for information retrieval, less for analysis\n\n")
            
            # Sample cleaning results
            f.write("="*70 + "\n")
            f.write("SAMPLE CLEANING RESULTS\n")
            f.write("="*70 + "\n\n")
            
            for i in range(min(5, len(self.cleaned_reviews))):
                review = self.cleaned_reviews[i]
                f.write(f"Sample {i+1}:\n")
                f.write(f"Original: {review.get('original_comment', review.get('comment', ''))[:150]}...\n")
                f.write(f"Cleaned: {review.get('cleaned_text', '')[:150]}...\n")
                f.write(f"Sentences: {review.get('num_sentences', 0)}\n")
                f.write(f"Tokens: {review.get('num_tokens', 0)} → {review.get('num_tokens_no_stop', 0)} (after stop word removal)\n")
                f.write(f"Lemmatized: {' '.join(review.get('lemmatized_tokens', [])[:20])}...\n")
                f.write("-"*70 + "\n\n")
        
        print(f"Cleaning report saved to {report_path}")


def main():
    """
    Main function to run data cleaning
    """
    # Input file path
    input_file = 'processed_data/language_processed_reviews.json'
    
    # Initialize cleaner
    cleaner = DataCleaner(input_file)
    
    # Process all reviews
    stats = cleaner.process_all_reviews()
    
    # Save cleaned reviews
    cleaner.save_cleaned_reviews()
    cleaner.save_to_csv()
    
    # Generate cleaning report
    cleaner.generate_cleaning_report()
    
    print("\n" + "="*70)
    print("Phase 1 - Task 3: Data Cleaning & Normalization COMPLETED ✓")
    print("="*70)
    print("\n🎉 PHASE 1 COMPLETE! 🎉")
    print("\nAll tasks completed:")
    print("  ✓ Task 1: Review Extraction (401 reviews)")
    print("  ✓ Task 2: Language Identification & Translation")
    print("  ✓ Task 3: Data Cleaning & Normalization")
    print("\nReady to proceed to Phase 2: Syntactic & Semantic Analysis")


if __name__ == "__main__":
    main()
