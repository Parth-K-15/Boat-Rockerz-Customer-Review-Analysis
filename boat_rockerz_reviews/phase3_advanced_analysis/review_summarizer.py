"""
Review Summarization using Classical NLP Methods
Phase 3 - Task 1

This script creates extractive summaries of customer reviews using:
- TF-IDF vectorization
- Cosine similarity
- Sentence ranking
- Clustering-based selection
"""

import json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans
import nltk
from nltk.tokenize import sent_tokenize
import pickle
import os
from datetime import datetime
from collections import Counter

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')


class ReviewSummarizer:
    def __init__(self, input_file, output_dir='../phase3_advanced_analysis'):
        """
        Initialize review summarizer
        
        Args:
            input_file (str): Path to sentiment reviews JSON
            output_dir (str): Directory to save results
        """
        self.input_file = input_file
        self.output_dir = output_dir
        self.reviews = []
        self.all_sentences = []
        self.sentence_to_review = {}
        
        # Create output directory
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Load reviews
        self.load_reviews()
    
    def load_reviews(self):
        """Load reviews from JSON file"""
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.reviews = json.load(f)
        print(f"Loaded {len(self.reviews)} reviews")
    
    def extract_sentences(self):
        """Extract all sentences from reviews"""
        print("\nExtracting sentences from reviews...")
        
        for idx, review in enumerate(self.reviews):
            text = review.get('cleaned_text', '')
            if text:
                sentences = sent_tokenize(text)
                for sent in sentences:
                    if len(sent.split()) >= 3:  # Only sentences with 3+ words
                        self.all_sentences.append(sent)
                        self.sentence_to_review[sent] = idx
        
        print(f"Extracted {len(self.all_sentences)} sentences from {len(self.reviews)} reviews")
        return self.all_sentences
    
    def create_tfidf_summary(self, n_sentences=10):
        """
        Create extractive summary using TF-IDF scoring
        
        Args:
            n_sentences (int): Number of sentences to include
            
        Returns:
            list: Top N sentences
        """
        print("\n" + "="*70)
        print("TF-IDF EXTRACTIVE SUMMARIZATION")
        print("="*70)
        
        if not self.all_sentences:
            self.extract_sentences()
        
        # Create TF-IDF vectors
        vectorizer = TfidfVectorizer(
            max_features=500,
            stop_words='english',
            ngram_range=(1, 2)
        )
        
        tfidf_matrix = vectorizer.fit_transform(self.all_sentences)
        
        # Calculate sentence scores (sum of TF-IDF values)
        sentence_scores = np.asarray(tfidf_matrix.sum(axis=1)).flatten()
        
        # Get top N sentences
        top_indices = sentence_scores.argsort()[-n_sentences:][::-1]
        top_sentences = [(self.all_sentences[i], sentence_scores[i]) for i in top_indices]
        
        print(f"\nTop {n_sentences} sentences by TF-IDF score:")
        for rank, (sent, score) in enumerate(top_sentences, 1):
            print(f"\n{rank}. (Score: {score:.3f})")
            print(f"   {sent[:150]}..." if len(sent) > 150 else f"   {sent}")
        
        return top_sentences
    
    def create_centroid_summary(self, n_sentences=10):
        """
        Create summary by selecting sentences closest to centroid
        
        Args:
            n_sentences (int): Number of sentences
            
        Returns:
            list: Sentences closest to centroid
        """
        print("\n" + "="*70)
        print("CENTROID-BASED SUMMARIZATION")
        print("="*70)
        
        if not self.all_sentences:
            self.extract_sentences()
        
        # Create TF-IDF vectors
        vectorizer = TfidfVectorizer(
            max_features=500,
            stop_words='english'
        )
        
        tfidf_matrix = vectorizer.fit_transform(self.all_sentences)
        
        # Calculate centroid (mean vector)
        centroid = np.asarray(tfidf_matrix.mean(axis=0))
        
        # Calculate cosine similarity to centroid
        similarities = cosine_similarity(tfidf_matrix, centroid)
        
        # Get top N sentences
        top_indices = similarities.flatten().argsort()[-n_sentences:][::-1]
        top_sentences = [(self.all_sentences[i], similarities[i][0]) for i in top_indices]
        
        print(f"\nTop {n_sentences} sentences closest to centroid:")
        for rank, (sent, score) in enumerate(top_sentences, 1):
            print(f"\n{rank}. (Similarity: {score:.3f})")
            print(f"   {sent[:150]}..." if len(sent) > 150 else f"   {sent}")
        
        return top_sentences
    
    def create_cluster_summary(self, n_clusters=5, sentences_per_cluster=2):
        """
        Create summary by clustering sentences and selecting representatives
        
        Args:
            n_clusters (int): Number of clusters
            sentences_per_cluster (int): Sentences to select from each cluster
            
        Returns:
            list: Representative sentences
        """
        print("\n" + "="*70)
        print("CLUSTER-BASED SUMMARIZATION")
        print("="*70)
        
        if not self.all_sentences:
            self.extract_sentences()
        
        # Create TF-IDF vectors
        vectorizer = TfidfVectorizer(
            max_features=500,
            stop_words='english'
        )
        
        tfidf_matrix = vectorizer.fit_transform(self.all_sentences)
        
        # Perform K-means clustering
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        cluster_labels = kmeans.fit_predict(tfidf_matrix)
        
        # Select sentences from each cluster
        summary_sentences = []
        
        print(f"\nClustering {len(self.all_sentences)} sentences into {n_clusters} clusters...")
        
        for cluster_id in range(n_clusters):
            # Get sentences in this cluster
            cluster_indices = np.where(cluster_labels == cluster_id)[0]
            
            if len(cluster_indices) == 0:
                continue
            
            # Calculate distance to cluster center
            cluster_center = kmeans.cluster_centers_[cluster_id]
            distances = cosine_similarity(
                tfidf_matrix[cluster_indices],
                cluster_center.reshape(1, -1)
            ).flatten()
            
            # Get closest sentences
            closest_indices = distances.argsort()[-sentences_per_cluster:][::-1]
            
            print(f"\nCluster {cluster_id + 1} ({len(cluster_indices)} sentences):")
            for i, idx in enumerate(closest_indices):
                sent_idx = cluster_indices[idx]
                sent = self.all_sentences[sent_idx]
                similarity = distances[idx]
                
                summary_sentences.append((sent, similarity, cluster_id))
                print(f"  {i+1}. (Sim: {similarity:.3f}) {sent[:100]}...")
        
        return summary_sentences
    
    def create_sentiment_based_summary(self, n_positive=5, n_negative=5):
        """
        Create summary highlighting positive and negative aspects
        
        Args:
            n_positive (int): Number of positive sentences
            n_negative (int): Number of negative sentences
            
        Returns:
            dict: Positive and negative summaries
        """
        print("\n" + "="*70)
        print("SENTIMENT-BASED SUMMARIZATION")
        print("="*70)
        
        # Separate reviews by sentiment
        positive_reviews = [r for r in self.reviews if r.get('vader_label') == 'positive']
        negative_reviews = [r for r in self.reviews if r.get('vader_label') == 'negative']
        
        print(f"\nPositive reviews: {len(positive_reviews)}")
        print(f"Negative reviews: {len(negative_reviews)}")
        
        # Extract sentences from positive reviews
        positive_sentences = []
        for review in positive_reviews:
            text = review.get('cleaned_text', '')
            if text:
                sentences = sent_tokenize(text)
                for sent in sentences:
                    if len(sent.split()) >= 3:
                        positive_sentences.append((sent, review.get('vader_compound', 0)))
        
        # Extract sentences from negative reviews
        negative_sentences = []
        for review in negative_reviews:
            text = review.get('cleaned_text', '')
            if text:
                sentences = sent_tokenize(text)
                for sent in sentences:
                    if len(sent.split()) >= 3:
                        negative_sentences.append((sent, review.get('vader_compound', 0)))
        
        # Sort by sentiment score and select top N
        positive_sentences.sort(key=lambda x: x[1], reverse=True)
        negative_sentences.sort(key=lambda x: x[1])
        
        top_positive = positive_sentences[:n_positive]
        top_negative = negative_sentences[:n_negative]
        
        print(f"\n--- TOP {n_positive} POSITIVE HIGHLIGHTS ---")
        for rank, (sent, score) in enumerate(top_positive, 1):
            print(f"\n{rank}. (Compound: {score:.3f})")
            print(f"   {sent}")
        
        print(f"\n--- TOP {n_negative} NEGATIVE CONCERNS ---")
        for rank, (sent, score) in enumerate(top_negative, 1):
            print(f"\n{rank}. (Compound: {score:.3f})")
            print(f"   {sent}")
        
        return {
            'positive': top_positive,
            'negative': top_negative
        }
    
    def create_aspect_based_summary(self):
        """
        Create summary organized by product aspects
        
        Returns:
            dict: Summaries by aspect
        """
        print("\n" + "="*70)
        print("ASPECT-BASED SUMMARIZATION")
        print("="*70)
        
        # Define aspects and keywords
        aspects = {
            'Sound Quality': ['sound', 'audio', 'bass', 'music', 'clear', 'quality', 'noise'],
            'Battery Life': ['battery', 'backup', 'charge', 'charging', 'hour', 'life'],
            'Comfort & Design': ['comfortable', 'design', 'ear', 'wear', 'look', 'fit', 'head'],
            'Connectivity': ['bluetooth', 'connect', 'connection', 'pair', 'pairing', 'wireless'],
            'Value for Money': ['price', 'money', 'value', 'worth', 'budget', 'cheap'],
            'Build Quality': ['build', 'quality', 'material', 'plastic', 'sturdy', 'durable']
        }
        
        aspect_summaries = {}
        
        for aspect, keywords in aspects.items():
            # Find sentences mentioning this aspect
            aspect_sentences = []
            
            for review in self.reviews:
                text = review.get('cleaned_text_lower', '')
                if text:
                    sentences = sent_tokenize(text)
                    for sent in sentences:
                        # Check if sentence contains aspect keywords
                        if any(keyword in sent.lower() for keyword in keywords):
                            aspect_sentences.append({
                                'text': sent,
                                'sentiment': review.get('vader_compound', 0),
                                'rating': review.get('rating', 0)
                            })
            
            # Get top 3 sentences by sentiment
            if aspect_sentences:
                aspect_sentences.sort(key=lambda x: abs(x['sentiment']), reverse=True)
                top_sentences = aspect_sentences[:3]
                
                aspect_summaries[aspect] = top_sentences
                
                print(f"\n{aspect} ({len(aspect_sentences)} mentions):")
                for i, sent_info in enumerate(top_sentences, 1):
                    print(f"  {i}. [{sent_info['sentiment']:.2f}] {sent_info['text'][:100]}...")
            else:
                aspect_summaries[aspect] = []
                print(f"\n{aspect}: No mentions found")
        
        return aspect_summaries
    
    def create_overall_summary(self):
        """
        Create comprehensive overall summary
        
        Returns:
            dict: Complete summary
        """
        print("\n" + "="*70)
        print("CREATING COMPREHENSIVE SUMMARY")
        print("="*70)
        
        # TF-IDF based
        tfidf_summary = self.create_tfidf_summary(n_sentences=5)
        
        # Centroid based
        centroid_summary = self.create_centroid_summary(n_sentences=5)
        
        # Cluster based
        cluster_summary = self.create_cluster_summary(n_clusters=5, sentences_per_cluster=1)
        
        # Sentiment based
        sentiment_summary = self.create_sentiment_based_summary(n_positive=3, n_negative=3)
        
        # Aspect based
        aspect_summary = self.create_aspect_based_summary()
        
        # Calculate statistics
        stats = {
            'total_reviews': len(self.reviews),
            'total_sentences': len(self.all_sentences),
            'positive_reviews': sum(1 for r in self.reviews if r.get('vader_label') == 'positive'),
            'negative_reviews': sum(1 for r in self.reviews if r.get('vader_label') == 'negative'),
            'neutral_reviews': sum(1 for r in self.reviews if r.get('vader_label') == 'neutral'),
            'avg_sentiment': np.mean([r.get('vader_compound', 0) for r in self.reviews])
        }
        
        print("\n" + "="*70)
        print("SUMMARY STATISTICS")
        print("="*70)
        print(f"Total Reviews: {stats['total_reviews']}")
        print(f"Total Sentences: {stats['total_sentences']}")
        print(f"Positive: {stats['positive_reviews']} ({stats['positive_reviews']/stats['total_reviews']*100:.1f}%)")
        print(f"Negative: {stats['negative_reviews']} ({stats['negative_reviews']/stats['total_reviews']*100:.1f}%)")
        print(f"Neutral: {stats['neutral_reviews']} ({stats['neutral_reviews']/stats['total_reviews']*100:.1f}%)")
        print(f"Average Sentiment: {stats['avg_sentiment']:.3f}")
        
        return {
            'tfidf_summary': [(sent, float(score)) for sent, score in tfidf_summary],
            'centroid_summary': [(sent, float(score)) for sent, score in centroid_summary],
            'cluster_summary': [(sent, float(score), int(cluster)) for sent, score, cluster in cluster_summary],
            'sentiment_summary': {
                'positive': [(sent, float(score)) for sent, score in sentiment_summary['positive']],
                'negative': [(sent, float(score)) for sent, score in sentiment_summary['negative']]
            },
            'aspect_summary': aspect_summary,
            'statistics': stats
        }
    
    def save_results(self, summary):
        """Save summarization results"""
        filepath = os.path.join(self.output_dir, 'review_summaries.json')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        
        print(f"\n\nSummaries saved to {filepath}")
    
    def save_report(self, summary):
        """Save human-readable summary report"""
        filepath = os.path.join(self.output_dir, 'summary_report.txt')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("REVIEW SUMMARIZATION REPORT\n")
            f.write("boAt Rockerz 450 - Customer Reviews Analysis\n")
            f.write("="*70 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            # Statistics
            stats = summary['statistics']
            f.write("OVERVIEW\n")
            f.write("-" * 70 + "\n")
            f.write(f"Total Reviews Analyzed: {stats['total_reviews']}\n")
            f.write(f"Sentiment Distribution: {stats['positive_reviews']} Positive, ")
            f.write(f"{stats['negative_reviews']} Negative, {stats['neutral_reviews']} Neutral\n")
            f.write(f"Overall Sentiment Score: {stats['avg_sentiment']:.3f} (Positive)\n\n")
            
            # Top sentences
            f.write("KEY HIGHLIGHTS (TF-IDF)\n")
            f.write("-" * 70 + "\n")
            for i, (sent, score) in enumerate(summary['tfidf_summary'][:5], 1):
                f.write(f"{i}. {sent}\n\n")
            
            # Sentiment-based
            f.write("\nPOSITIVE HIGHLIGHTS\n")
            f.write("-" * 70 + "\n")
            for i, (sent, score) in enumerate(summary['sentiment_summary']['positive'], 1):
                f.write(f"{i}. {sent}\n\n")
            
            f.write("\nAREAS FOR IMPROVEMENT\n")
            f.write("-" * 70 + "\n")
            for i, (sent, score) in enumerate(summary['sentiment_summary']['negative'], 1):
                f.write(f"{i}. {sent}\n\n")
            
            # Aspect-based
            f.write("\nASPECT-BASED ANALYSIS\n")
            f.write("-" * 70 + "\n")
            for aspect, sentences in summary['aspect_summary'].items():
                f.write(f"\n{aspect}:\n")
                if sentences:
                    for sent_info in sentences:
                        f.write(f"  • {sent_info['text']}\n")
                else:
                    f.write("  (No specific mentions)\n")
        
        print(f"Report saved to {filepath}")


def main():
    """Main function"""
    input_file = '../phase2_syntactic_semantic/sentiment_reviews.json'
    
    summarizer = ReviewSummarizer(input_file)
    
    # Create comprehensive summary
    summary = summarizer.create_overall_summary()
    
    # Save results
    summarizer.save_results(summary)
    summarizer.save_report(summary)
    
    print("\n" + "="*70)
    print("Phase 3 - Task 1: Review Summarization COMPLETED ✓")
    print("="*70)


if __name__ == "__main__":
    main()
