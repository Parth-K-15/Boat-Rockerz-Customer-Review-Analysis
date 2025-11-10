"""
Sentiment Analysis
Phase 2 - Task 3

This script implements sentiment analysis using:
1. Lexicon-based approach (VADER, TextBlob)
2. LSTM neural network (classical, non-Transformer)
"""

import json
import pandas as pd
import numpy as np
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from collections import Counter
from datetime import datetime
import os
import pickle

# Keras for LSTM
from tensorflow import keras
from keras.models import Sequential
from keras.layers import LSTM, Dense, Embedding, Dropout, Bidirectional
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.model_selection import train_test_split


class SentimentAnalyzer:
    def __init__(self, input_file, output_dir='../phase2_syntactic_semantic'):
        """
        Initialize sentiment analyzer
        
        Args:
            input_file (str): Path to NER reviews JSON
            output_dir (str): Directory to save results
        """
        self.input_file = input_file
        self.output_dir = output_dir
        self.reviews = []
        self.sentiment_reviews = []
        
        # Initialize lexicon-based analyzers
        self.vader = SentimentIntensityAnalyzer()
        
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
    
    def analyze_vader(self, text):
        """
        Analyze sentiment using VADER (Valence Aware Dictionary and sEntiment Reasoner)
        Best for social media text
        
        Args:
            text (str): Text to analyze
            
        Returns:
            dict: Sentiment scores
        """
        scores = self.vader.polarity_scores(text)
        return {
            'vader_negative': scores['neg'],
            'vader_neutral': scores['neu'],
            'vader_positive': scores['pos'],
            'vader_compound': scores['compound'],
            'vader_label': 'positive' if scores['compound'] >= 0.05 else ('negative' if scores['compound'] <= -0.05 else 'neutral')
        }
    
    def analyze_textblob(self, text):
        """
        Analyze sentiment using TextBlob
        
        Args:
            text (str): Text to analyze
            
        Returns:
            dict: Sentiment scores
        """
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        return {
            'textblob_polarity': polarity,
            'textblob_subjectivity': subjectivity,
            'textblob_label': 'positive' if polarity > 0.1 else ('negative' if polarity < -0.1 else 'neutral')
        }
    
    def lexicon_based_analysis(self):
        """
        Perform lexicon-based sentiment analysis on all reviews
        """
        print("\n" + "="*70)
        print("LEXICON-BASED SENTIMENT ANALYSIS")
        print("="*70)
        
        vader_labels = []
        textblob_labels = []
        vader_compounds = []
        textblob_polarities = []
        
        for idx, review in enumerate(self.reviews, 1):
            if idx % 50 == 0:
                print(f"Analyzing review {idx}/{len(self.reviews)}...")
            
            text = review.get('cleaned_text', '')
            
            if not text:
                continue
            
            # VADER analysis
            vader_result = self.analyze_vader(text)
            
            # TextBlob analysis
            textblob_result = self.analyze_textblob(text)
            
            # Collect statistics
            vader_labels.append(vader_result['vader_label'])
            textblob_labels.append(textblob_result['textblob_label'])
            vader_compounds.append(vader_result['vader_compound'])
            textblob_polarities.append(textblob_result['textblob_polarity'])
            
            # Create sentiment review
            sentiment_review = review.copy()
            sentiment_review.update(vader_result)
            sentiment_review.update(textblob_result)
            sentiment_review['sentiment_timestamp'] = datetime.now().isoformat()
            
            self.sentiment_reviews.append(sentiment_review)
        
        # Print statistics
        vader_dist = Counter(vader_labels)
        textblob_dist = Counter(textblob_labels)
        
        print("\n" + "="*70)
        print("LEXICON-BASED SENTIMENT STATISTICS")
        print("="*70)
        print(f"Total Reviews Analyzed: {len(self.sentiment_reviews)}")
        
        print(f"\nVADER Sentiment Distribution:")
        for label, count in vader_dist.most_common():
            percentage = (count / len(vader_labels)) * 100
            print(f"  {label.capitalize()}: {count} ({percentage:.1f}%)")
        print(f"  Average Compound Score: {np.mean(vader_compounds):.3f}")
        
        print(f"\nTextBlob Sentiment Distribution:")
        for label, count in textblob_dist.most_common():
            percentage = (count / len(textblob_labels)) * 100
            print(f"  {label.capitalize()}: {count} ({percentage:.1f}%)")
        print(f"  Average Polarity: {np.mean(textblob_polarities):.3f}")
        
        print("="*70 + "\n")
        
        return {
            'vader_distribution': vader_dist,
            'textblob_distribution': textblob_dist,
            'vader_avg_compound': np.mean(vader_compounds),
            'textblob_avg_polarity': np.mean(textblob_polarities)
        }
    
    def prepare_lstm_data(self):
        """
        Prepare data for LSTM training
        
        Returns:
            tuple: Training data
        """
        print("\n" + "="*70)
        print("PREPARING DATA FOR LSTM")
        print("="*70)
        
        # Get texts and labels - ensure both are same length
        texts = []
        labels = []
        
        for review in self.sentiment_reviews:
            text = review.get('cleaned_text_lower', '')
            vader_compound = review.get('vader_compound')
            
            if text and vader_compound is not None:
                texts.append(text)
                
                # Use VADER compound score to create labels
                if vader_compound >= 0.05:
                    labels.append(2)  # Positive
                elif vader_compound <= -0.05:
                    labels.append(0)  # Negative
                else:
                    labels.append(1)  # Neutral
        
        print(f"Prepared {len(texts)} samples")
        
        # Tokenize
        tokenizer = Tokenizer(num_words=5000, oov_token='<OOV>')
        tokenizer.fit_on_texts(texts)
        sequences = tokenizer.texts_to_sequences(texts)
        
        # Pad sequences
        max_length = 100
        padded = pad_sequences(sequences, maxlen=max_length, padding='post', truncating='post')
        
        # Convert labels to numpy array
        labels = np.array(labels)
        
        print(f"Vocabulary size: {len(tokenizer.word_index)}")
        print(f"Sequence length: {max_length}")
        print(f"Label distribution: {Counter(labels)}")
        
        # Handle class imbalance - use stratify only if we have enough samples per class
        label_counts = Counter(labels)
        if min(label_counts.values()) >= 2:
            X_train, X_test, y_train, y_test = train_test_split(
                padded, labels, test_size=0.2, random_state=42, stratify=labels
            )
        else:
            print("Warning: Some classes have too few samples, skipping stratification")
            X_train, X_test, y_train, y_test = train_test_split(
                padded, labels, test_size=0.2, random_state=42
            )
        
        print(f"Training samples: {len(X_train)}")
        print(f"Test samples: {len(X_test)}")
        
        return X_train, X_test, y_train, y_test, tokenizer, max_length
    
    def build_lstm_model(self, vocab_size, max_length):
        """
        Build LSTM model for sentiment classification
        
        Args:
            vocab_size (int): Vocabulary size
            max_length (int): Maximum sequence length
            
        Returns:
            keras.Model: LSTM model
        """
        print("\n" + "="*70)
        print("BUILDING LSTM MODEL")
        print("="*70)
        
        model = Sequential([
            Embedding(vocab_size, 64, input_length=max_length),
            Bidirectional(LSTM(64, return_sequences=True)),
            Dropout(0.5),
            Bidirectional(LSTM(32)),
            Dropout(0.5),
            Dense(24, activation='relu'),
            Dropout(0.5),
            Dense(3, activation='softmax')  # 3 classes: negative, neutral, positive
        ])
        
        model.compile(
            loss='sparse_categorical_crossentropy',
            optimizer='adam',
            metrics=['accuracy']
        )
        
        print(model.summary())
        
        return model
    
    def train_lstm(self):
        """
        Train LSTM model
        """
        # Prepare data
        X_train, X_test, y_train, y_test, tokenizer, max_length = self.prepare_lstm_data()
        
        # Build model
        vocab_size = min(len(tokenizer.word_index) + 1, 5000)
        model = self.build_lstm_model(vocab_size, max_length)
        
        # Train
        print("\n" + "="*70)
        print("TRAINING LSTM MODEL")
        print("="*70)
        
        history = model.fit(
            X_train, y_train,
            epochs=10,
            batch_size=32,
            validation_split=0.2,
            verbose=1
        )
        
        # Evaluate
        print("\n" + "="*70)
        print("EVALUATING LSTM MODEL")
        print("="*70)
        
        test_loss, test_acc = model.evaluate(X_test, y_test, verbose=0)
        print(f"Test Accuracy: {test_acc:.4f}")
        print(f"Test Loss: {test_loss:.4f}")
        
        # Save model
        model.save(os.path.join(self.output_dir, 'lstm_sentiment_model.h5'))
        
        # Save tokenizer
        with open(os.path.join(self.output_dir, 'lstm_tokenizer.pkl'), 'wb') as f:
            pickle.dump((tokenizer, max_length), f)
        
        print("\nLSTM model and tokenizer saved")
        
        return model, history, test_acc
    
    def identify_key_phrases(self):
        """
        Identify key phrases contributing to positive and negative sentiment
        """
        print("\n" + "="*70)
        print("IDENTIFYING KEY SENTIMENT PHRASES")
        print("="*70)
        
        positive_reviews = [r for r in self.sentiment_reviews if r.get('vader_label') == 'positive']
        negative_reviews = [r for r in self.sentiment_reviews if r.get('vader_label') == 'negative']
        
        # Get top positive reviews
        positive_reviews.sort(key=lambda x: x.get('vader_compound', 0), reverse=True)
        
        # Get top negative reviews
        negative_reviews.sort(key=lambda x: x.get('vader_compound', 0))
        
        print(f"\nTop 5 Most Positive Reviews:")
        for i, review in enumerate(positive_reviews[:5], 1):
            print(f"\n{i}. Score: {review.get('vader_compound', 0):.3f}")
            print(f"   Text: {review.get('cleaned_text', '')[:150]}...")
        
        print(f"\nTop 5 Most Negative Reviews:")
        for i, review in enumerate(negative_reviews[:5], 1):
            print(f"\n{i}. Score: {review.get('vader_compound', 0):.3f}")
            print(f"   Text: {review.get('cleaned_text', '')[:150]}...")
        
        print("\n" + "="*70)
        
        return positive_reviews, negative_reviews
    
    def save_results(self):
        """Save sentiment analysis results"""
        filepath = os.path.join(self.output_dir, 'sentiment_reviews.json')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.sentiment_reviews, f, ensure_ascii=False, indent=2)
        
        print(f"\nSentiment reviews saved to {filepath}")
    
    def save_analysis(self, stats, lstm_acc):
        """Save sentiment analysis report"""
        filepath = os.path.join(self.output_dir, 'sentiment_analysis.txt')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("SENTIMENT ANALYSIS REPORT\n")
            f.write("="*70 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write("OVERALL SENTIMENT DISTRIBUTION\n")
            f.write("-" * 70 + "\n\n")
            
            f.write("VADER Results:\n")
            total = sum(stats['vader_distribution'].values())
            for label, count in stats['vader_distribution'].most_common():
                percentage = (count / total) * 100
                f.write(f"  {label.capitalize()}: {count} ({percentage:.1f}%)\n")
            f.write(f"  Average Compound: {stats['vader_avg_compound']:.3f}\n\n")
            
            f.write("TextBlob Results:\n")
            total = sum(stats['textblob_distribution'].values())
            for label, count in stats['textblob_distribution'].most_common():
                percentage = (count / total) * 100
                f.write(f"  {label.capitalize()}: {count} ({percentage:.1f}%)\n")
            f.write(f"  Average Polarity: {stats['textblob_avg_polarity']:.3f}\n\n")
            
            f.write(f"LSTM Model Accuracy: {lstm_acc:.4f}\n\n")
            
            f.write("="*70 + "\n")
            f.write("PRODUCT SENTIMENT SUMMARY\n")
            f.write("="*70 + "\n\n")
            
            if stats['vader_avg_compound'] > 0.05:
                f.write("Overall Product Sentiment: POSITIVE ✓\n")
            elif stats['vader_avg_compound'] < -0.05:
                f.write("Overall Product Sentiment: NEGATIVE ✗\n")
            else:
                f.write("Overall Product Sentiment: NEUTRAL ○\n")
            
            f.write(f"\nThe boAt Rockerz 450 has received predominantly ")
            vader_dist = stats['vader_distribution']
            if vader_dist['positive'] > vader_dist['negative']:
                f.write("positive feedback from customers.\n")
            else:
                f.write("mixed feedback from customers.\n")
        
        print(f"Sentiment analysis report saved to {filepath}")


def main():
    """Main function"""
    input_file = '../phase2_syntactic_semantic/ner_reviews.json'
    
    analyzer = SentimentAnalyzer(input_file)
    
    # Lexicon-based analysis
    stats = analyzer.lexicon_based_analysis()
    
    # LSTM analysis
    model, history, lstm_acc = analyzer.train_lstm()
    
    # Identify key phrases
    pos_reviews, neg_reviews = analyzer.identify_key_phrases()
    
    # Save results
    analyzer.save_results()
    analyzer.save_analysis(stats, lstm_acc)
    
    print("\n" + "="*70)
    print("Phase 2 - Task 3: Sentiment Analysis COMPLETED ✓")
    print("="*70)
    print("\nImplemented:")
    print("  ✓ VADER sentiment analyzer")
    print("  ✓ TextBlob sentiment analyzer")
    print("  ✓ LSTM neural network model")
    print(f"  ✓ LSTM Accuracy: {lstm_acc:.2%}")


if __name__ == "__main__":
    main()
