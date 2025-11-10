"""
Named Entity Recognition (NER) & Information Extraction
Phase 2 - Task 2

This script extracts named entities and creates vector representations
(Bag-of-Words, TF-IDF, Word2Vec).
"""

import json
import pandas as pd
import spacy
import numpy as np
from collections import Counter
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from gensim.models import Word2Vec
from datetime import datetime
import os
import pickle


class NERExtractor:
    def __init__(self, input_file, output_dir='../phase2_syntactic_semantic'):
        """
        Initialize NER extractor
        
        Args:
            input_file (str): Path to POS-tagged reviews JSON
            output_dir (str): Directory to save results
        """
        self.input_file = input_file
        self.output_dir = output_dir
        self.reviews = []
        self.ner_reviews = []
        
        # Load spaCy model for NER
        print("Loading spaCy model for NER...")
        self.nlp = spacy.load('en_core_web_sm')
        
        # Create output directory
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Load reviews
        self.load_reviews()
    
    def load_reviews(self):
        """Load reviews"""
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.reviews = json.load(f)
        print(f"Loaded {len(self.reviews)} reviews")
    
    def extract_entities_spacy(self, text):
        """
        Extract named entities using spaCy
        
        Args:
            text (str): Text to process
            
        Returns:
            list: List of (entity, label) tuples
        """
        doc = self.nlp(text)
        entities = [(ent.text, ent.label_) for ent in doc.ents]
        return entities
    
    def extract_product_features(self, text):
        """
        Extract product-specific features using rule-based approach
        
        Args:
            text (str): Review text
            
        Returns:
            dict: Extracted features
        """
        text_lower = text.lower()
        features = {
            'sound_mentioned': any(word in text_lower for word in ['sound', 'audio', 'music']),
            'bass_mentioned': 'bass' in text_lower,
            'battery_mentioned': any(word in text_lower for word in ['battery', 'backup', 'charge']),
            'design_mentioned': any(word in text_lower for word in ['design', 'look', 'color', 'colour']),
            'comfort_mentioned': any(word in text_lower for word in ['comfort', 'ear', 'fit', 'wear']),
            'connectivity_mentioned': any(word in text_lower for word in ['bluetooth', 'connection', 'pair', 'connect']),
            'quality_mentioned': 'quality' in text_lower,
            'price_mentioned': any(word in text_lower for word in ['price', 'money', 'value', 'cheap', 'expensive']),
            'build_mentioned': any(word in text_lower for word in ['build', 'material', 'durable', 'break']),
        }
        return features
    
    def process_ner(self):
        """
        Process all reviews for NER
        """
        print("\n" + "="*70)
        print("NAMED ENTITY RECOGNITION")
        print("="*70)
        
        all_entities = []
        all_labels = []
        product_features_stats = Counter()
        
        for idx, review in enumerate(self.reviews, 1):
            if idx % 50 == 0:
                print(f"Processing review {idx}/{len(self.reviews)}...")
            
            text = review.get('cleaned_text', '')
            
            if not text:
                continue
            
            # Extract entities
            entities = self.extract_entities_spacy(text)
            
            # Extract product features
            features = self.extract_product_features(text)
            
            # Collect statistics
            all_entities.extend([ent for ent, _ in entities])
            all_labels.extend([label for _, label in entities])
            for feature, present in features.items():
                if present:
                    product_features_stats[feature] += 1
            
            # Create NER review
            ner_review = review.copy()
            ner_review['entities'] = entities
            ner_review['product_features'] = features
            ner_review['ner_timestamp'] = datetime.now().isoformat()
            
            self.ner_reviews.append(ner_review)
        
        # Analyze distributions
        entity_distribution = Counter(all_entities)
        label_distribution = Counter(all_labels)
        
        # Print statistics
        print("\n" + "="*70)
        print("NER STATISTICS")
        print("="*70)
        print(f"Total Reviews Processed: {len(self.ner_reviews)}")
        print(f"Total Entities Extracted: {len(all_entities)}")
        print(f"\nEntity Label Distribution:")
        for label, count in label_distribution.most_common():
            print(f"  {label}: {count}")
        
        print(f"\nTop 20 Most Mentioned Entities:")
        for entity, count in entity_distribution.most_common(20):
            print(f"  {entity}: {count}")
        
        print(f"\nProduct Features Mentioned:")
        for feature, count in sorted(product_features_stats.items(), key=lambda x: x[1], reverse=True):
            feature_name = feature.replace('_mentioned', '').replace('_', ' ').title()
            percentage = (count / len(self.ner_reviews)) * 100
            print(f"  {feature_name}: {count} ({percentage:.1f}%)")
        
        print("="*70 + "\n")
        
        return {
            'entity_distribution': entity_distribution,
            'label_distribution': label_distribution,
            'product_features_stats': product_features_stats
        }
    
    def create_bow_representation(self):
        """
        Create Bag-of-Words representation
        
        Returns:
            tuple: (vectorizer, bow_matrix)
        """
        print("\n" + "="*70)
        print("CREATING BAG-OF-WORDS REPRESENTATION")
        print("="*70)
        
        # Get cleaned texts
        texts = [review.get('cleaned_text_lower', '') for review in self.ner_reviews]
        
        # Create BoW vectorizer
        vectorizer = CountVectorizer(max_features=1000, min_df=2, max_df=0.8)
        bow_matrix = vectorizer.fit_transform(texts)
        
        print(f"Vocabulary size: {len(vectorizer.vocabulary_)}")
        print(f"Matrix shape: {bow_matrix.shape}")
        print(f"Sparsity: {(1.0 - bow_matrix.nnz / (bow_matrix.shape[0] * bow_matrix.shape[1])) * 100:.2f}%")
        
        # Save
        with open(os.path.join(self.output_dir, 'bow_vectorizer.pkl'), 'wb') as f:
            pickle.dump(vectorizer, f)
        
        np.save(os.path.join(self.output_dir, 'bow_matrix.npy'), bow_matrix.toarray())
        
        print("BoW representation saved")
        print("="*70 + "\n")
        
        return vectorizer, bow_matrix
    
    def create_tfidf_representation(self):
        """
        Create TF-IDF representation
        
        Returns:
            tuple: (vectorizer, tfidf_matrix)
        """
        print("\n" + "="*70)
        print("CREATING TF-IDF REPRESENTATION")
        print("="*70)
        
        # Get cleaned texts
        texts = [review.get('cleaned_text_lower', '') for review in self.ner_reviews]
        
        # Create TF-IDF vectorizer
        vectorizer = TfidfVectorizer(max_features=1000, min_df=2, max_df=0.8)
        tfidf_matrix = vectorizer.fit_transform(texts)
        
        print(f"Vocabulary size: {len(vectorizer.vocabulary_)}")
        print(f"Matrix shape: {tfidf_matrix.shape}")
        
        # Get top TF-IDF terms
        feature_names = vectorizer.get_feature_names_out()
        tfidf_scores = np.asarray(tfidf_matrix.mean(axis=0)).flatten()
        top_indices = tfidf_scores.argsort()[-20:][::-1]
        
        print(f"\nTop 20 Terms by Average TF-IDF Score:")
        for idx in top_indices:
            print(f"  {feature_names[idx]}: {tfidf_scores[idx]:.4f}")
        
        # Save
        with open(os.path.join(self.output_dir, 'tfidf_vectorizer.pkl'), 'wb') as f:
            pickle.dump(vectorizer, f)
        
        np.save(os.path.join(self.output_dir, 'tfidf_matrix.npy'), tfidf_matrix.toarray())
        
        print("\nTF-IDF representation saved")
        print("="*70 + "\n")
        
        return vectorizer, tfidf_matrix
    
    def create_word2vec_embeddings(self):
        """
        Create Word2Vec embeddings
        
        Returns:
            Word2Vec model
        """
        print("\n" + "="*70)
        print("CREATING WORD2VEC EMBEDDINGS")
        print("="*70)
        
        # Prepare sentences (list of token lists)
        sentences = [review.get('lemmatized_tokens', []) for review in self.ner_reviews if review.get('lemmatized_tokens')]
        
        print(f"Training on {len(sentences)} reviews...")
        
        # Train Word2Vec model
        # Using CBOW (sg=0) - classical approach
        model = Word2Vec(
            sentences=sentences,
            vector_size=100,
            window=5,
            min_count=2,
            workers=4,
            sg=0,  # CBOW algorithm (non-Transformer)
            epochs=10
        )
        
        print(f"Vocabulary size: {len(model.wv)}")
        print(f"Vector size: {model.vector_size}")
        
        # Test similarity
        print(f"\nSample Word Similarities:")
        test_words = ['sound', 'bass', 'battery', 'quality', 'good']
        for word in test_words:
            if word in model.wv:
                similar = model.wv.most_similar(word, topn=5)
                print(f"\n  '{word}' is similar to:")
                for similar_word, score in similar:
                    print(f"    - {similar_word}: {score:.3f}")
        
        # Save model
        model.save(os.path.join(self.output_dir, 'word2vec_model.bin'))
        
        print("\nWord2Vec model saved")
        print("="*70 + "\n")
        
        return model
    
    def save_results(self):
        """Save NER results"""
        filepath = os.path.join(self.output_dir, 'ner_reviews.json')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.ner_reviews, f, ensure_ascii=False, indent=2)
        
        print(f"NER reviews saved to {filepath}")
    
    def save_analysis(self, stats):
        """Save NER analysis"""
        filepath = os.path.join(self.output_dir, 'ner_analysis.txt')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("NAMED ENTITY RECOGNITION & INFORMATION EXTRACTION\n")
            f.write("="*70 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write("ENTITY LABELS:\n")
            for label, count in stats['label_distribution'].most_common():
                f.write(f"  {label}: {count}\n")
            
            f.write("\nTOP ENTITIES:\n")
            for entity, count in stats['entity_distribution'].most_common(50):
                f.write(f"  {entity}: {count}\n")
            
            f.write("\nPRODUCT FEATURES ANALYSIS:\n")
            total = len(self.ner_reviews)
            for feature, count in sorted(stats['product_features_stats'].items(), key=lambda x: x[1], reverse=True):
                feature_name = feature.replace('_mentioned', '').replace('_', ' ').title()
                percentage = (count / total) * 100
                f.write(f"  {feature_name}: {count} ({percentage:.1f}%)\n")
        
        print(f"NER analysis saved to {filepath}")


def main():
    """Main function"""
    input_file = '../phase2_syntactic_semantic/pos_tagged_reviews.json'
    
    extractor = NERExtractor(input_file)
    
    # NER
    stats = extractor.process_ner()
    extractor.save_results()
    extractor.save_analysis(stats)
    
    # Vector representations
    bow_vec, bow_matrix = extractor.create_bow_representation()
    tfidf_vec, tfidf_matrix = extractor.create_tfidf_representation()
    w2v_model = extractor.create_word2vec_embeddings()
    
    print("\n" + "="*70)
    print("Phase 2 - Task 2: NER & Vector Representations COMPLETED ✓")
    print("="*70)
    print("\nCreated:")
    print("  ✓ Named Entity Recognition")
    print("  ✓ Bag-of-Words representation")
    print("  ✓ TF-IDF representation")
    print("  ✓ Word2Vec embeddings")


if __name__ == "__main__":
    main()
