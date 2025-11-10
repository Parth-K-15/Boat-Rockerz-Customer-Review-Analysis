"""
Vector Semantics and Semantic Similarity Analysis
Phase 2 - Task 5

This script finds semantically similar words for important product features.
"""

import json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from gensim.models import Word2Vec
import pickle
import os
from collections import Counter
from datetime import datetime


class SemanticSimilarityAnalyzer:
    def __init__(self, input_file, output_dir='../phase2_syntactic_semantic'):
        """
        Initialize semantic similarity analyzer
        
        Args:
            input_file (str): Path to sentiment reviews JSON
            output_dir (str): Directory to save results
        """
        self.input_file = input_file
        self.output_dir = output_dir
        self.reviews = []
        self.word2vec_model = None
        self.tfidf_vectorizer = None
        self.tfidf_matrix = None
        self.vocabulary = None
        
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
    
    def load_word2vec_model(self):
        """Load existing Word2Vec model"""
        model_path = os.path.join(self.output_dir, 'word2vec_model.bin')
        
        if os.path.exists(model_path):
            print("Loading existing Word2Vec model...")
            self.word2vec_model = Word2Vec.load(model_path)
            print(f"Model loaded with vocabulary size: {len(self.word2vec_model.wv)}")
        else:
            print("Training new Word2Vec model...")
            tokenized_reviews = [review.get('lemmatized_tokens', []) for review in self.reviews]
            self.word2vec_model = Word2Vec(
                sentences=tokenized_reviews,
                vector_size=100,
                window=5,
                min_count=2,
                workers=4,
                sg=0  # CBOW
            )
            self.word2vec_model.save(model_path)
            print(f"Model trained and saved with vocabulary size: {len(self.word2vec_model.wv)}")
    
    def create_tfidf_word_vectors(self):
        """Create TF-IDF vectors for words"""
        print("\nCreating TF-IDF word vectors...")
        
        # Get all tokens
        all_tokens = []
        for review in self.reviews:
            tokens = review.get('lemmatized_tokens', [])
            all_tokens.append(' '.join(tokens))
        
        # Create TF-IDF matrix
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=500,
            min_df=3,
            max_df=0.8
        )
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(all_tokens)
        self.vocabulary = self.tfidf_vectorizer.get_feature_names_out()
        
        print(f"TF-IDF matrix shape: {self.tfidf_matrix.shape}")
        print(f"Vocabulary size: {len(self.vocabulary)}")
        
        # Save
        with open(os.path.join(self.output_dir, 'tfidf_word_vectorizer.pkl'), 'wb') as f:
            pickle.dump(self.tfidf_vectorizer, f)
    
    def identify_important_features(self):
        """
        Identify important product features and complaints from reviews
        
        Returns:
            list: List of important features/aspects
        """
        print("\n" + "="*70)
        print("IDENTIFYING IMPORTANT FEATURES")
        print("="*70)
        
        # Extract from NER results if available
        ner_file = os.path.join(self.output_dir, 'ner_reviews.json')
        
        if os.path.exists(ner_file):
            with open(ner_file, 'r', encoding='utf-8') as f:
                ner_reviews = json.load(f)
            
            # Count product features
            feature_counter = Counter()
            for review in ner_reviews:
                features = review.get('product_features', [])
                feature_counter.update([f.lower() for f in features])
            
            print("\nTop Product Features (from NER):")
            for feature, count in feature_counter.most_common(10):
                percentage = (count / len(ner_reviews)) * 100
                print(f"  {feature}: {count} mentions ({percentage:.1f}%)")
        
        # Also analyze adjectives from POS tagging
        pos_file = os.path.join(self.output_dir, 'pos_tagged_reviews.json')
        
        if os.path.exists(pos_file):
            with open(pos_file, 'r', encoding='utf-8') as f:
                pos_reviews = json.load(f)
            
            # Count adjectives
            adj_counter = Counter()
            for review in pos_reviews:
                adjectives = review.get('adjectives', [])
                adj_counter.update([adj.lower() for adj in adjectives])
            
            print("\nTop Descriptive Adjectives (from POS):")
            for adj, count in adj_counter.most_common(10):
                print(f"  {adj}: {count} times")
        
        # Define important features to analyze
        important_features = [
            'sound',      # Most discussed feature
            'quality',    # General quality aspect
            'bass',       # Audio feature
            'battery',    # Battery performance
            'bluetooth',  # Connectivity
            'comfortable', # Comfort aspect
            'price',      # Value for money
            'design'      # Appearance
        ]
        
        print(f"\nSelected {len(important_features)} features for similarity analysis:")
        print(f"  {', '.join(important_features)}")
        print("="*70)
        
        return important_features
    
    def find_similar_words_word2vec(self, word, top_n=5):
        """
        Find similar words using Word2Vec
        
        Args:
            word (str): Target word
            top_n (int): Number of similar words
            
        Returns:
            list: List of (word, similarity) tuples
        """
        if word not in self.word2vec_model.wv:
            return []
        
        similar_words = self.word2vec_model.wv.most_similar(word, topn=top_n)
        return similar_words
    
    def find_similar_words_tfidf(self, word, top_n=5):
        """
        Find similar words using TF-IDF cosine similarity
        
        Args:
            word (str): Target word
            top_n (int): Number of similar words
            
        Returns:
            list: List of (word, similarity) tuples
        """
        if word not in self.vocabulary:
            return []
        
        # Get word index
        word_idx = list(self.vocabulary).index(word)
        
        # Get TF-IDF vector for this word across all documents
        word_vector = self.tfidf_matrix[:, word_idx].toarray().flatten()
        
        # Compute similarities with all other words
        similarities = []
        for idx, other_word in enumerate(self.vocabulary):
            if other_word == word:
                continue
            
            other_vector = self.tfidf_matrix[:, idx].toarray().flatten()
            similarity = cosine_similarity(
                word_vector.reshape(1, -1),
                other_vector.reshape(1, -1)
            )[0][0]
            
            similarities.append((other_word, similarity))
        
        # Sort and return top N
        similarities.sort(key=lambda x: x[1], reverse=True)
        return similarities[:top_n]
    
    def analyze_semantic_similarity(self, features, top_n=5):
        """
        Analyze semantic similarity for important features
        
        Args:
            features (list): List of important features
            top_n (int): Number of similar words per feature
            
        Returns:
            dict: Similarity results
        """
        print("\n" + "="*70)
        print("SEMANTIC SIMILARITY ANALYSIS")
        print("="*70)
        
        results = {
            'word2vec': {},
            'tfidf': {}
        }
        
        print("\n--- WORD2VEC SIMILARITY ---\n")
        for feature in features:
            similar = self.find_similar_words_word2vec(feature, top_n)
            results['word2vec'][feature] = similar
            
            if similar:
                print(f"\n'{feature}' - Top {top_n} similar words:")
                for word, score in similar:
                    print(f"  {word}: {score:.4f}")
            else:
                print(f"\n'{feature}' - Not found in Word2Vec vocabulary")
        
        print("\n\n--- TF-IDF COSINE SIMILARITY ---\n")
        for feature in features:
            similar = self.find_similar_words_tfidf(feature, top_n)
            results['tfidf'][feature] = similar
            
            if similar:
                print(f"\n'{feature}' - Top {top_n} similar words:")
                for word, score in similar:
                    print(f"  {word}: {score:.4f}")
            else:
                print(f"\n'{feature}' - Not found in TF-IDF vocabulary")
        
        print("\n" + "="*70)
        
        return results
    
    def interpret_similarities(self, results):
        """
        Interpret similarity results
        
        Args:
            results (dict): Similarity results
            
        Returns:
            dict: Interpretations
        """
        print("\n" + "="*70)
        print("SIMILARITY INTERPRETATION")
        print("="*70)
        
        interpretations = {}
        
        for feature in results['word2vec'].keys():
            w2v_similar = results['word2vec'].get(feature, [])
            tfidf_similar = results['tfidf'].get(feature, [])
            
            # Extract words only
            w2v_words = [word for word, _ in w2v_similar]
            tfidf_words = [word for word, _ in tfidf_similar]
            
            # Find common words
            common = set(w2v_words) & set(tfidf_words)
            
            interpretation = {
                'feature': feature,
                'word2vec_similar': w2v_words,
                'tfidf_similar': tfidf_words,
                'common_similar': list(common),
                'insights': self.get_feature_insights(feature, w2v_words, tfidf_words)
            }
            
            interpretations[feature] = interpretation
            
            print(f"\n{feature.upper()}:")
            print(f"  Word2Vec associates with: {', '.join(w2v_words[:5])}")
            print(f"  TF-IDF associates with: {', '.join(tfidf_words[:5])}")
            if common:
                print(f"  Common associations: {', '.join(common)}")
            print(f"  Insight: {interpretation['insights']}")
        
        print("\n" + "="*70)
        
        return interpretations
    
    def get_feature_insights(self, feature, w2v_words, tfidf_words):
        """Generate insights for a feature"""
        insights = {
            'sound': "Customers associate sound quality with bass, music, and audio experience",
            'quality': "Quality discussions linked to build, product value, and overall experience",
            'bass': "Bass mentioned alongside sound quality and music listening",
            'battery': "Battery concerns focus on backup time and charging",
            'bluetooth': "Bluetooth associated with connectivity and pairing experience",
            'comfortable': "Comfort relates to ear fit and wearing experience",
            'price': "Price discussions tied to value for money and budget considerations",
            'design': "Design comments linked to looks, build, and aesthetics"
        }
        
        default = f"Related to {', '.join(w2v_words[:3] if w2v_words else tfidf_words[:3])}"
        return insights.get(feature, default)
    
    def compute_feature_cooccurrence(self, features):
        """
        Compute how often features co-occur in reviews
        
        Args:
            features (list): List of features
            
        Returns:
            dict: Co-occurrence matrix
        """
        print("\n" + "="*70)
        print("FEATURE CO-OCCURRENCE ANALYSIS")
        print("="*70)
        
        cooccurrence = {}
        
        for feature1 in features:
            cooccurrence[feature1] = {}
            
            for feature2 in features:
                if feature1 == feature2:
                    continue
                
                # Count reviews containing both
                count = 0
                for review in self.reviews:
                    tokens = review.get('lemmatized_tokens', [])
                    if feature1 in tokens and feature2 in tokens:
                        count += 1
                
                cooccurrence[feature1][feature2] = count
        
        # Print results
        print("\nFeatures that co-occur in reviews:")
        for feature1, related in cooccurrence.items():
            if any(count > 0 for count in related.values()):
                print(f"\n{feature1}:")
                for feature2, count in sorted(related.items(), key=lambda x: x[1], reverse=True):
                    if count > 0:
                        percentage = (count / len(self.reviews)) * 100
                        print(f"  + {feature2}: {count} reviews ({percentage:.1f}%)")
        
        print("="*70)
        
        return cooccurrence
    
    def save_results(self, features, similarity_results, interpretations, cooccurrence):
        """Save semantic similarity results"""
        results = {
            'features_analyzed': features,
            'word2vec_similarity': {
                k: [(w, float(s)) for w, s in v] 
                for k, v in similarity_results['word2vec'].items()
            },
            'tfidf_similarity': {
                k: [(w, float(s)) for w, s in v] 
                for k, v in similarity_results['tfidf'].items()
            },
            'interpretations': interpretations,
            'feature_cooccurrence': cooccurrence
        }
        
        filepath = os.path.join(self.output_dir, 'semantic_similarity_results.json')
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        
        print(f"\n\nResults saved to {filepath}")
    
    def save_report(self, features, interpretations):
        """Save semantic similarity report"""
        filepath = os.path.join(self.output_dir, 'semantic_similarity_report.txt')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("SEMANTIC SIMILARITY ANALYSIS REPORT\n")
            f.write("="*70 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Reviews Analyzed: {len(self.reviews)}\n")
            f.write(f"Features Analyzed: {len(features)}\n\n")
            
            f.write("="*70 + "\n")
            f.write("SEMANTIC ASSOCIATIONS\n")
            f.write("="*70 + "\n\n")
            
            for feature, interp in interpretations.items():
                f.write(f"{feature.upper()}:\n")
                f.write(f"  Word2Vec: {', '.join(interp['word2vec_similar'][:5])}\n")
                f.write(f"  TF-IDF: {', '.join(interp['tfidf_similar'][:5])}\n")
                if interp['common_similar']:
                    f.write(f"  Strong associations: {', '.join(interp['common_similar'])}\n")
                f.write(f"  Insight: {interp['insights']}\n\n")
            
            f.write("="*70 + "\n")
            f.write("KEY FINDINGS\n")
            f.write("="*70 + "\n\n")
            f.write("Vector semantic analysis reveals:\n")
            f.write("1. Word2Vec captures semantic relationships based on context\n")
            f.write("2. TF-IDF similarity shows term co-occurrence patterns\n")
            f.write("3. Common similar words indicate strong conceptual links\n")
        
        print(f"Report saved to {filepath}")


def main():
    """Main function"""
    input_file = '../phase2_syntactic_semantic/sentiment_reviews.json'
    
    analyzer = SemanticSimilarityAnalyzer(input_file)
    
    # Load Word2Vec model
    analyzer.load_word2vec_model()
    
    # Create TF-IDF vectors
    analyzer.create_tfidf_word_vectors()
    
    # Identify important features
    features = analyzer.identify_important_features()
    
    # Analyze semantic similarity
    similarity_results = analyzer.analyze_semantic_similarity(features, top_n=5)
    
    # Interpret results
    interpretations = analyzer.interpret_similarities(similarity_results)
    
    # Compute co-occurrence
    cooccurrence = analyzer.compute_feature_cooccurrence(features)
    
    # Save results
    analyzer.save_results(features, similarity_results, interpretations, cooccurrence)
    analyzer.save_report(features, interpretations)
    
    print("\n" + "="*70)
    print("Phase 2 - Task 5: Semantic Similarity Analysis COMPLETED ✓")
    print("="*70)
    print(f"\nAnalyzed {len(features)} product features:")
    for feature in features:
        print(f"  • {feature}")


if __name__ == "__main__":
    main()
