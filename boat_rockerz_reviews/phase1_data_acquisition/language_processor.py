"""
Language Identification & Translation
Phase 1 - Task 2

This script identifies the language of each review (Hindi/English) and translates
non-English reviews to English using non-Transformer methods.
"""

import json
import pandas as pd
from langdetect import detect, DetectorFactory
from langdetect.lang_detect_exception import LangDetectException
from deep_translator import GoogleTranslator
import time
import random
from datetime import datetime
import os

# Set seed for consistent language detection
DetectorFactory.seed = 0


class LanguageProcessor:
    def __init__(self, input_file, output_dir='processed_data'):
        """
        Initialize the language processor
        
        Args:
            input_file (str): Path to input JSON file with reviews
            output_dir (str): Directory to save processed data
        """
        self.input_file = input_file
        self.output_dir = output_dir
        self.reviews = []
        self.processed_reviews = []
        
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
    
    def detect_language(self, text):
        """
        Detect the language of a text using langdetect (non-Transformer)
        
        Args:
            text (str): Text to detect language for
            
        Returns:
            str: Language code ('en', 'hi', etc.) or 'unknown'
        """
        if not text or len(text.strip()) < 3:
            return 'unknown'
        
        try:
            # langdetect uses n-gram based approach (non-Transformer)
            lang = detect(text)
            return lang
        except LangDetectException:
            return 'unknown'
    
    def is_hindi(self, text):
        """
        Check if text contains Hindi (Devanagari) characters
        
        Args:
            text (str): Text to check
            
        Returns:
            bool: True if Hindi characters found
        """
        # Devanagari Unicode range: 0900-097F
        for char in text:
            if '\u0900' <= char <= '\u097F':
                return True
        return False
    
    def translate_to_english(self, text, source_lang='hi'):
        """
        Translate text to English using Google Translate via deep-translator
        Note: Uses Google Translate API (non-Transformer library interface)
        
        Args:
            text (str): Text to translate
            source_lang (str): Source language code
            
        Returns:
            dict: Translation result with original and translated text
        """
        if not text or len(text.strip()) < 3:
            return {
                'original': text,
                'translated': text,
                'source_lang': 'unknown',
                'translation_success': False
            }
        
        try:
            # Translate using deep-translator (more stable)
            translator = GoogleTranslator(source=source_lang, target='en')
            translated_text = translator.translate(text)
            
            return {
                'original': text,
                'translated': translated_text,
                'source_lang': source_lang,
                'translation_success': True
            }
        except Exception as e:
            print(f"Translation error: {e}")
            # Try with auto-detect if specific language fails
            try:
                translator = GoogleTranslator(source='auto', target='en')
                translated_text = translator.translate(text)
                return {
                    'original': text,
                    'translated': translated_text,
                    'source_lang': 'auto',
                    'translation_success': True
                }
            except Exception as e2:
                print(f"Auto-translation also failed: {e2}")
                return {
                    'original': text,
                    'translated': text,
                    'source_lang': source_lang,
                    'translation_success': False,
                    'error': str(e)
                }
    
    def process_reviews(self):
        """
        Process all reviews: detect language and translate if needed
        """
        print("\n" + "="*70)
        print("LANGUAGE IDENTIFICATION & TRANSLATION")
        print("="*70)
        
        stats = {
            'total': len(self.reviews),
            'english': 0,
            'hindi': 0,
            'mixed': 0,
            'other': 0,
            'translated': 0,
            'translation_failed': 0
        }
        
        for idx, review in enumerate(self.reviews, 1):
            comment = review.get('comment', '')
            
            if idx % 50 == 0:
                print(f"Processing review {idx}/{len(self.reviews)}...")
            
            # Detect language
            detected_lang = self.detect_language(comment)
            has_hindi = self.is_hindi(comment)
            
            # Create processed review entry
            processed = review.copy()
            processed['detected_language'] = detected_lang
            processed['has_hindi_script'] = has_hindi
            processed['original_comment'] = comment
            
            # Classify and translate if needed
            if detected_lang == 'en' and not has_hindi:
                # Pure English
                stats['english'] += 1
                processed['language_category'] = 'English'
                processed['comment'] = comment  # Keep as is
                processed['was_translated'] = False
                
            elif detected_lang == 'hi' or has_hindi:
                # Hindi or mixed
                if detected_lang == 'hi' and has_hindi:
                    stats['hindi'] += 1
                    processed['language_category'] = 'Hindi'
                else:
                    stats['mixed'] += 1
                    processed['language_category'] = 'Mixed'
                
                # Translate to English
                print(f"Translating review {idx} ({detected_lang})...")
                translation_result = self.translate_to_english(comment, source_lang=detected_lang)
                
                if translation_result['translation_success']:
                    processed['comment'] = translation_result['translated']
                    processed['was_translated'] = True
                    stats['translated'] += 1
                else:
                    # Keep original if translation failed
                    processed['comment'] = comment
                    processed['was_translated'] = False
                    processed['translation_error'] = translation_result.get('error', 'Unknown error')
                    stats['translation_failed'] += 1
                
                # Small delay to avoid rate limiting
                time.sleep(random.uniform(0.5, 1.5))
                
            else:
                # Other languages
                stats['other'] += 1
                processed['language_category'] = f'Other ({detected_lang})'
                
                # Try to translate to English anyway
                if detected_lang != 'en':
                    translation_result = self.translate_to_english(comment, source_lang=detected_lang)
                    if translation_result['translation_success']:
                        processed['comment'] = translation_result['translated']
                        processed['was_translated'] = True
                        stats['translated'] += 1
                    else:
                        processed['comment'] = comment
                        processed['was_translated'] = False
                        stats['translation_failed'] += 1
                    
                    time.sleep(random.uniform(0.5, 1.5))
                else:
                    processed['comment'] = comment
                    processed['was_translated'] = False
            
            # Add processing timestamp
            processed['language_processing_timestamp'] = datetime.now().isoformat()
            
            self.processed_reviews.append(processed)
        
        # Print statistics
        print("\n" + "="*70)
        print("LANGUAGE PROCESSING STATISTICS")
        print("="*70)
        print(f"Total Reviews: {stats['total']}")
        print(f"English: {stats['english']} ({stats['english']/stats['total']*100:.1f}%)")
        print(f"Hindi: {stats['hindi']} ({stats['hindi']/stats['total']*100:.1f}%)")
        print(f"Mixed (Hindi+English): {stats['mixed']} ({stats['mixed']/stats['total']*100:.1f}%)")
        print(f"Other Languages: {stats['other']} ({stats['other']/stats['total']*100:.1f}%)")
        print(f"\nTranslated Successfully: {stats['translated']}")
        print(f"Translation Failed: {stats['translation_failed']}")
        print("="*70 + "\n")
        
        return stats
    
    def save_processed_reviews(self, filename='language_processed_reviews.json'):
        """
        Save processed reviews to JSON file
        
        Args:
            filename (str): Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.processed_reviews, f, ensure_ascii=False, indent=2)
        
        print(f"Processed reviews saved to {filepath}")
    
    def save_to_csv(self, filename='language_processed_reviews.csv'):
        """
        Save processed reviews to CSV file
        
        Args:
            filename (str): Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        
        df = pd.DataFrame(self.processed_reviews)
        df.to_csv(filepath, index=False, encoding='utf-8')
        
        print(f"Processed reviews saved to {filepath}")
    
    def generate_translation_report(self):
        """
        Generate a detailed translation report
        """
        report_path = os.path.join(self.output_dir, 'translation_report.txt')
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("TRANSLATION REPORT\n")
            f.write("="*70 + "\n\n")
            f.write(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Reviews Processed: {len(self.processed_reviews)}\n\n")
            
            # Sample translations
            f.write("="*70 + "\n")
            f.write("SAMPLE TRANSLATIONS\n")
            f.write("="*70 + "\n\n")
            
            translated_count = 0
            for review in self.processed_reviews:
                if review.get('was_translated') and translated_count < 10:
                    f.write(f"Review #{translated_count + 1}\n")
                    f.write(f"Language: {review.get('language_category')}\n")
                    f.write(f"Original: {review.get('original_comment', '')[:200]}...\n")
                    f.write(f"Translated: {review.get('comment', '')[:200]}...\n")
                    f.write("-"*70 + "\n\n")
                    translated_count += 1
            
            # Translation method and limitations
            f.write("="*70 + "\n")
            f.write("TRANSLATION METHOD & LIMITATIONS\n")
            f.write("="*70 + "\n\n")
            f.write("Method: Google Translate API (deep-translator library)\n")
            f.write("Language Detection: langdetect library (n-gram based, non-Transformer)\n\n")
            f.write("Limitations:\n")
            f.write("1. Translation quality may vary for colloquial/slang terms\n")
            f.write("2. Sentiment nuances might be lost in translation\n")
            f.write("3. Mixed language (Hinglish) text may have partial translations\n")
            f.write("4. Very short reviews may have inaccurate language detection\n")
            f.write("5. Rate limiting may affect processing speed\n\n")
            f.write("Sentiment Consistency:\n")
            f.write("- Sentiment analysis will be performed on translated text\n")
            f.write("- Emoji preservation helps maintain sentiment\n")
            f.write("- Manual verification recommended for critical insights\n")
        
        print(f"Translation report saved to {report_path}")


def main():
    """
    Main function to run language processing
    """
    # Input file path
    input_file = 'raw_data/boat_rockerz_reviews.json'
    
    # Initialize processor
    processor = LanguageProcessor(input_file)
    
    # Process reviews (detect language and translate)
    stats = processor.process_reviews()
    
    # Save processed reviews
    processor.save_processed_reviews()
    processor.save_to_csv()
    
    # Generate translation report
    processor.generate_translation_report()
    
    print("\n" + "="*70)
    print("Phase 1 - Task 2: Language Identification & Translation COMPLETED ✓")
    print("="*70)
    print("\nNext steps:")
    print("  1. Review the translation report in processed_data/")
    print("  2. Verify sample translations")
    print("  3. Proceed with data cleaning and normalization")


if __name__ == "__main__":
    main()
