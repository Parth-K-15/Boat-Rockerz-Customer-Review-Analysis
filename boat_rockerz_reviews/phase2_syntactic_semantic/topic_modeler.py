"""
Topic Modeling using Latent Semantic Analysis (LSA)
Phase 2 - Task 4

This script applies LSA to identify underlying topics/themes in reviews.
"""

import json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import Normalizer
from sklearn.pipeline import make_pipeline
import pickle
import os
from datetime import datetime


class TopicModeler:
    def __init__(self, input_file, output_dir='../phase2_syntactic_semantic'):
        """
        Initialize topic modeler
        
        Args:
            input_file (str): Path to sentiment reviews JSON
            output_dir (str): Directory to save results
        """
        self.input_file = input_file
        self.output_dir = output_dir
        self.reviews = []
        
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
    
    def perform_lsa(self, n_topics=5):
        """
        Perform Latent Semantic Analysis
        
        Args:
            n_topics (int): Number of topics to extract
            
        Returns:
            tuple: (svd_model, tfidf_vectorizer, doc_topic_matrix, feature_names)
        """
        print("\n" + "="*70)
        print("LATENT SEMANTIC ANALYSIS (LSA)")
        print("="*70)
        
        # Get cleaned texts
        texts = [review.get('cleaned_text_lower', '') for review in self.reviews 
                if review.get('cleaned_text_lower')]
        
        print(f"Analyzing {len(texts)} reviews...")
        
        # Create TF-IDF matrix
        print("\nCreating TF-IDF matrix...")
        vectorizer = TfidfVectorizer(
            max_features=1000,
            min_df=3,
            max_df=0.8,
            stop_words='english',
            ngram_range=(1, 2)  # Include bigrams
        )
        tfidf_matrix = vectorizer.fit_transform(texts)
        feature_names = vectorizer.get_feature_names_out()
        
        print(f"TF-IDF matrix shape: {tfidf_matrix.shape}")
        print(f"Vocabulary size: {len(feature_names)}")
        
        # Apply LSA (Truncated SVD)
        print(f"\nPerforming LSA with {n_topics} topics...")
        svd = TruncatedSVD(n_components=n_topics, random_state=42)
        normalizer = Normalizer(copy=False)
        lsa = make_pipeline(svd, normalizer)
        
        doc_topic_matrix = lsa.fit_transform(tfidf_matrix)
        
        print(f"Document-Topic matrix shape: {doc_topic_matrix.shape}")
        print(f"Explained variance ratio: {svd.explained_variance_ratio_.sum():.3f}")
        
        return svd, vectorizer, doc_topic_matrix, feature_names
    
    def extract_top_keywords(self, svd, feature_names, n_words=10):
        """
        Extract top keywords for each topic
        
        Args:
            svd: Fitted SVD model
            feature_names: Feature names from vectorizer
            n_words (int): Number of top words per topic
            
        Returns:
            dict: Topics with keywords
        """
        topics = {}
        
        for topic_idx, topic in enumerate(svd.components_):
            # Get top word indices
            top_indices = topic.argsort()[-n_words:][::-1]
            top_words = [feature_names[i] for i in top_indices]
            top_scores = [topic[i] for i in top_indices]
            
            topics[f"Topic {topic_idx + 1}"] = {
                'keywords': top_words,
                'scores': top_scores
            }
        
        return topics
    
    def interpret_topics(self, topics):
        """
        Interpret what each topic represents
        
        Args:
            topics (dict): Topics with keywords
            
        Returns:
            dict: Topics with interpretations
        """
        print("\n" + "="*70)
        print("TOPIC INTERPRETATION")
        print("="*70)
        
        interpretations = {}
        
        # Common theme patterns
        theme_patterns = {
            'sound_quality': ['sound', 'quality', 'bass', 'music', 'audio', 'clear', 'noise'],
            'battery_performance': ['battery', 'backup', 'hour', 'charge', 'charging', 'time', 'life'],
            'design_build': ['design', 'look', 'build', 'quality', 'color', 'material', 'comfortable'],
            'value_price': ['price', 'money', 'value', 'worth', 'cheap', 'budget', 'rupee'],
            'connectivity': ['bluetooth', 'connection', 'connect', 'wireless', 'pair', 'pairing'],
            'comfort_fit': ['comfortable', 'ear', 'wear', 'fit', 'head', 'pain', 'tight'],
            'overall_experience': ['good', 'nice', 'best', 'awesome', 'excellent', 'amazing', 'product']
        }
        
        for topic_name, topic_data in topics.items():
            keywords = topic_data['keywords']
            
            # Find matching themes
            theme_scores = {}
            for theme, patterns in theme_patterns.items():
                score = sum(1 for kw in keywords if any(p in kw.lower() for p in patterns))
                theme_scores[theme] = score
            
            # Get dominant theme
            dominant_theme = max(theme_scores.items(), key=lambda x: x[1])[0]
            
            # Create interpretation
            interpretation = {
                'keywords': keywords[:10],
                'theme': dominant_theme.replace('_', ' ').title(),
                'description': self.get_theme_description(dominant_theme, keywords)
            }
            
            interpretations[topic_name] = interpretation
            
            # Print
            print(f"\n{topic_name}: {interpretation['theme']}")
            print(f"  Keywords: {', '.join(keywords[:10])}")
            print(f"  Description: {interpretation['description']}")
        
        print("\n" + "="*70)
        
        return interpretations
    
    def get_theme_description(self, theme, keywords):
        """Get description for a theme"""
        descriptions = {
            'sound_quality': f"Customers discuss audio performance, focusing on {keywords[0]} and {keywords[1]}",
            'battery_performance': f"Reviews mention battery life and charging, highlighting {keywords[0]}",
            'design_build': f"Users comment on physical appearance and build quality, noting {keywords[0]}",
            'value_price': f"Customers evaluate price-to-performance ratio and value for money",
            'connectivity': f"Reviews discuss Bluetooth connectivity and pairing experience",
            'comfort_fit': f"Users share experiences about comfort and fit during extended use",
            'overall_experience': f"General satisfaction and overall product experience, emphasizing {keywords[0]}"
        }
        return descriptions.get(theme, f"Reviews discuss {', '.join(keywords[:3])}")
    
    def analyze_topic_distribution(self, doc_topic_matrix):
        """
        Analyze how topics are distributed across reviews
        
        Args:
            doc_topic_matrix: Document-topic matrix from LSA
            
        Returns:
            dict: Distribution statistics
        """
        print("\n" + "="*70)
        print("TOPIC DISTRIBUTION ANALYSIS")
        print("="*70)
        
        # Get dominant topic for each document
        dominant_topics = np.argmax(doc_topic_matrix, axis=1)
        
        # Count distribution
        from collections import Counter
        topic_counts = Counter(dominant_topics)
        
        print(f"\nNumber of reviews per dominant topic:")
        for topic_idx in sorted(topic_counts.keys()):
            count = topic_counts[topic_idx]
            percentage = (count / len(dominant_topics)) * 100
            print(f"  Topic {topic_idx + 1}: {count} reviews ({percentage:.1f}%)")
        
        # Average topic weights
        print(f"\nAverage topic weights across all reviews:")
        avg_weights = doc_topic_matrix.mean(axis=0)
        for idx, weight in enumerate(avg_weights):
            print(f"  Topic {idx + 1}: {weight:.3f}")
        
        return {
            'dominant_topics': dominant_topics,
            'topic_counts': topic_counts,
            'avg_weights': avg_weights
        }
    
    def get_representative_reviews(self, doc_topic_matrix, n_reviews=3):
        """
        Get representative reviews for each topic
        
        Args:
            doc_topic_matrix: Document-topic matrix
            n_reviews (int): Number of reviews per topic
            
        Returns:
            dict: Representative reviews per topic
        """
        print("\n" + "="*70)
        print("REPRESENTATIVE REVIEWS PER TOPIC")
        print("="*70)
        
        representative = {}
        
        for topic_idx in range(doc_topic_matrix.shape[1]):
            # Get reviews with highest weight for this topic
            topic_weights = doc_topic_matrix[:, topic_idx]
            top_review_indices = topic_weights.argsort()[-n_reviews:][::-1]
            
            topic_reviews = []
            print(f"\nTopic {topic_idx + 1} - Top {n_reviews} Representative Reviews:")
            for rank, review_idx in enumerate(top_review_indices, 1):
                review_text = self.reviews[review_idx].get('cleaned_text', '')[:200]
                weight = topic_weights[review_idx]
                print(f"  {rank}. (Weight: {weight:.3f}) {review_text}...")
                
                topic_reviews.append({
                    'review_index': int(review_idx),
                    'weight': float(weight),
                    'text': self.reviews[review_idx].get('cleaned_text', '')
                })
            
            representative[f"Topic {topic_idx + 1}"] = topic_reviews
        
        return representative
    
    def save_results(self, topics, interpretations, distribution, representative):
        """Save topic modeling results"""
        results = {
            'topics': {k: {'keywords': v['keywords'], 'scores': [float(s) for s in v['scores']]} 
                      for k, v in topics.items()},
            'interpretations': interpretations,
            'distribution': {
                'dominant_topics': [int(x) for x in distribution['dominant_topics']],
                'topic_counts': {int(k): int(v) for k, v in distribution['topic_counts'].items()},
                'avg_weights': [float(x) for x in distribution['avg_weights']]
            },
            'representative_reviews': representative
        }
        
        filepath = os.path.join(self.output_dir, 'topic_modeling_results.json')
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        
        print(f"\n\nResults saved to {filepath}")
    
    def save_report(self, interpretations):
        """Save topic modeling report"""
        filepath = os.path.join(self.output_dir, 'topic_modeling_report.txt')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("TOPIC MODELING REPORT (LSA)\n")
            f.write("="*70 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Reviews Analyzed: {len(self.reviews)}\n")
            f.write(f"Number of Topics: {len(interpretations)}\n\n")
            
            f.write("="*70 + "\n")
            f.write("IDENTIFIED TOPICS\n")
            f.write("="*70 + "\n\n")
            
            for topic_name, interp in interpretations.items():
                f.write(f"{topic_name}: {interp['theme']}\n")
                f.write(f"Keywords: {', '.join(interp['keywords'])}\n")
                f.write(f"Description: {interp['description']}\n\n")
            
            f.write("="*70 + "\n")
            f.write("CUSTOMER PERCEPTION INSIGHTS\n")
            f.write("="*70 + "\n\n")
            f.write("Based on the identified topics, customers perceive the boAt Rockerz 450 as:\n\n")
            
            themes = [interp['theme'] for interp in interpretations.values()]
            f.write(f"1. Primary discussion areas: {', '.join(set(themes))}\n")
            f.write(f"2. Most emphasized features: {interpretations['Topic 1']['keywords'][0]}, ")
            f.write(f"{interpretations['Topic 1']['keywords'][1]}\n")
            f.write(f"3. Key selling points emerge from topics focusing on quality and performance\n")
        
        print(f"Report saved to {filepath}")


def main():
    """Main function"""
    input_file = '../phase2_syntactic_semantic/sentiment_reviews.json'
    
    modeler = TopicModeler(input_file)
    
    # Perform LSA
    svd, vectorizer, doc_topic_matrix, feature_names = modeler.perform_lsa(n_topics=5)
    
    # Extract topics
    topics = modeler.extract_top_keywords(svd, feature_names, n_words=15)
    
    # Interpret topics
    interpretations = modeler.interpret_topics(topics)
    
    # Analyze distribution
    distribution = modeler.analyze_topic_distribution(doc_topic_matrix)
    
    # Get representative reviews
    representative = modeler.get_representative_reviews(doc_topic_matrix, n_reviews=3)
    
    # Save results
    modeler.save_results(topics, interpretations, distribution, representative)
    modeler.save_report(interpretations)
    
    print("\n" + "="*70)
    print("Phase 2 - Task 4: Topic Modeling (LSA) COMPLETED ✓")
    print("="*70)
    print(f"\nIdentified {len(topics)} topics:")
    for topic_name, interp in interpretations.items():
        print(f"  • {interp['theme']}")


if __name__ == "__main__":
    main()
