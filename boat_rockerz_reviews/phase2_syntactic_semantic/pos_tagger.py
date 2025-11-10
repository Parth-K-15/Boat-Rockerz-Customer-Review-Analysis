"""
Part-of-Speech (POS) Tagging
Phase 2 - Task 1

This script performs POS tagging on all preprocessed review comments using
NLTK and spaCy (non-Transformer models).
"""

import json
import pandas as pd
import nltk
import spacy
from collections import Counter
from datetime import datetime
import os

# Download required NLTK data
try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')

try:
    nltk.data.find('taggers/averaged_perceptron_tagger_eng')
except LookupError:
    nltk.download('averaged_perceptron_tagger_eng')


class POSTagger:
    def __init__(self, input_file, output_dir='../phase2_syntactic_semantic'):
        """
        Initialize the POS tagger
        
        Args:
            input_file (str): Path to cleaned reviews JSON
            output_dir (str): Directory to save results
        """
        self.input_file = input_file
        self.output_dir = output_dir
        self.reviews = []
        self.tagged_reviews = []
        
        # Load spaCy model (statistical, non-Transformer)
        print("Loading spaCy model (en_core_web_sm - statistical, non-Transformer)...")
        self.nlp = spacy.load('en_core_web_sm')
        
        # Create output directory
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Load reviews
        self.load_reviews()
    
    def load_reviews(self):
        """Load cleaned reviews"""
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.reviews = json.load(f)
        print(f"Loaded {len(self.reviews)} reviews")
    
    def tag_with_nltk(self, tokens):
        """
        Tag tokens using NLTK's averaged perceptron tagger
        
        Args:
            tokens (list): List of word tokens
            
        Returns:
            list: List of (token, tag) tuples
        """
        return nltk.pos_tag(tokens)
    
    def tag_with_spacy(self, text):
        """
        Tag text using spaCy's statistical model
        
        Args:
            text (str): Text to tag
            
        Returns:
            list: List of (token, pos, tag) tuples
        """
        doc = self.nlp(text)
        return [(token.text, token.pos_, token.tag_) for token in doc]
    
    def analyze_pos_distribution(self, pos_tags):
        """
        Analyze distribution of POS tags
        
        Args:
            pos_tags (list): List of POS tags
            
        Returns:
            Counter: Distribution of tags
        """
        return Counter(pos_tags)
    
    def extract_adjectives(self, tagged_tokens):
        """
        Extract adjectives (important for product descriptions)
        
        Args:
            tagged_tokens (list): List of (token, tag) tuples
            
        Returns:
            list: List of adjectives
        """
        # NLTK tags: JJ (adjective), JJR (comparative), JJS (superlative)
        adjectives = [token for token, tag in tagged_tokens 
                     if tag in ['JJ', 'JJR', 'JJS']]
        return adjectives
    
    def extract_verbs(self, tagged_tokens):
        """
        Extract verbs (indicating actions)
        
        Args:
            tagged_tokens (list): List of (token, tag) tuples
            
        Returns:
            list: List of verbs
        """
        # NLTK tags: VB, VBD, VBG, VBN, VBP, VBZ
        verbs = [token for token, tag in tagged_tokens 
                if tag.startswith('VB')]
        return verbs
    
    def extract_nouns(self, tagged_tokens):
        """
        Extract nouns (product features, components)
        
        Args:
            tagged_tokens (list): List of (token, tag) tuples
            
        Returns:
            list: List of nouns
        """
        # NLTK tags: NN, NNS, NNP, NNPS
        nouns = [token for token, tag in tagged_tokens 
                if tag.startswith('NN')]
        return nouns
    
    def process_reviews(self):
        """
        Process all reviews with POS tagging
        """
        print("\n" + "="*70)
        print("POS TAGGING")
        print("="*70)
        
        all_pos_tags = []
        all_adjectives = []
        all_verbs = []
        all_nouns = []
        
        for idx, review in enumerate(self.reviews, 1):
            if idx % 50 == 0:
                print(f"Processing review {idx}/{len(self.reviews)}...")
            
            # Get cleaned text and tokens
            text = review.get('cleaned_text', '')
            tokens = review.get('lemmatized_tokens', [])
            
            if not tokens:
                continue
            
            # POS tagging with NLTK
            nltk_tagged = self.tag_with_nltk(tokens)
            
            # POS tagging with spaCy (more detailed)
            spacy_tagged = self.tag_with_spacy(text)
            
            # Extract specific POS categories
            adjectives = self.extract_adjectives(nltk_tagged)
            verbs = self.extract_verbs(nltk_tagged)
            nouns = self.extract_nouns(nltk_tagged)
            
            # Collect statistics
            all_pos_tags.extend([tag for _, tag in nltk_tagged])
            all_adjectives.extend(adjectives)
            all_verbs.extend(verbs)
            all_nouns.extend(nouns)
            
            # Create tagged review
            tagged_review = review.copy()
            tagged_review['nltk_pos_tags'] = nltk_tagged
            tagged_review['spacy_pos_tags'] = spacy_tagged
            tagged_review['adjectives'] = adjectives
            tagged_review['verbs'] = verbs
            tagged_review['nouns'] = nouns
            tagged_review['pos_tagging_timestamp'] = datetime.now().isoformat()
            
            self.tagged_reviews.append(tagged_review)
        
        # Analyze distributions
        pos_distribution = self.analyze_pos_distribution(all_pos_tags)
        adj_distribution = Counter(all_adjectives)
        verb_distribution = Counter(all_verbs)
        noun_distribution = Counter(all_nouns)
        
        # Print statistics
        print("\n" + "="*70)
        print("POS TAGGING STATISTICS")
        print("="*70)
        print(f"Total Reviews Processed: {len(self.tagged_reviews)}")
        print(f"Total POS Tags: {len(all_pos_tags)}")
        print(f"\nTop 10 POS Tags:")
        for tag, count in pos_distribution.most_common(10):
            print(f"  {tag}: {count}")
        
        print(f"\nTop 20 Adjectives (Product Descriptors):")
        for adj, count in adj_distribution.most_common(20):
            print(f"  {adj}: {count}")
        
        print(f"\nTop 20 Verbs (Actions):")
        for verb, count in verb_distribution.most_common(20):
            print(f"  {verb}: {count}")
        
        print(f"\nTop 20 Nouns (Features/Components):")
        for noun, count in noun_distribution.most_common(20):
            print(f"  {noun}: {count}")
        
        print("="*70 + "\n")
        
        return {
            'pos_distribution': pos_distribution,
            'adj_distribution': adj_distribution,
            'verb_distribution': verb_distribution,
            'noun_distribution': noun_distribution
        }
    
    def save_results(self, filename='pos_tagged_reviews.json'):
        """Save tagged reviews"""
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.tagged_reviews, f, ensure_ascii=False, indent=2)
        
        print(f"Tagged reviews saved to {filepath}")
    
    def save_analysis(self, stats):
        """Save POS analysis results"""
        filepath = os.path.join(self.output_dir, 'pos_analysis.txt')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("POS TAGGING ANALYSIS REPORT\n")
            f.write("="*70 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Reviews: {len(self.tagged_reviews)}\n\n")
            
            f.write("="*70 + "\n")
            f.write("POS TAG DISTRIBUTION\n")
            f.write("="*70 + "\n")
            for tag, count in stats['pos_distribution'].most_common(20):
                f.write(f"{tag:10} {count:6} {'#' * (count // 100)}\n")
            
            f.write("\n" + "="*70 + "\n")
            f.write("TOP ADJECTIVES (Product Descriptors)\n")
            f.write("="*70 + "\n")
            for adj, count in stats['adj_distribution'].most_common(50):
                f.write(f"{adj:20} {count:5}\n")
            
            f.write("\n" + "="*70 + "\n")
            f.write("TOP VERBS (Actions/Experiences)\n")
            f.write("="*70 + "\n")
            for verb, count in stats['verb_distribution'].most_common(50):
                f.write(f"{verb:20} {count:5}\n")
            
            f.write("\n" + "="*70 + "\n")
            f.write("TOP NOUNS (Features/Components)\n")
            f.write("="*70 + "\n")
            for noun, count in stats['noun_distribution'].most_common(50):
                f.write(f"{noun:20} {count:5}\n")
            
            f.write("\n" + "="*70 + "\n")
            f.write("INSIGHTS\n")
            f.write("="*70 + "\n\n")
            f.write("Key Product Descriptors (Adjectives):\n")
            f.write("- " + ", ".join([adj for adj, _ in stats['adj_distribution'].most_common(10)]) + "\n\n")
            f.write("Common Actions (Verbs):\n")
            f.write("- " + ", ".join([verb for verb, _ in stats['verb_distribution'].most_common(10)]) + "\n\n")
            f.write("Frequently Mentioned Features (Nouns):\n")
            f.write("- " + ", ".join([noun for noun, _ in stats['noun_distribution'].most_common(10)]) + "\n")
        
        print(f"POS analysis saved to {filepath}")


def main():
    """Main function"""
    input_file = '../phase1_data_acquisition/processed_data/cleaned_reviews.json'
    
    tagger = POSTagger(input_file)
    stats = tagger.process_reviews()
    tagger.save_results()
    tagger.save_analysis(stats)
    
    print("\n" + "="*70)
    print("Phase 2 - Task 1: POS Tagging COMPLETED ✓")
    print("="*70)


if __name__ == "__main__":
    main()
