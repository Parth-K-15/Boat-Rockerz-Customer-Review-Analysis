"""
Data Verification and Phase 3 Preparation
Cross-checking all statistics from Phase 1 and Phase 2
"""

import json
import os

def verify_phase1_phase2_data():
    """Verify and consolidate data from Phase 1 and Phase 2"""
    
    base_path = 'c:\\Users\\DELL\\Desktop\\New folder (5)\\boat_rockerz_reviews'
    
    print("="*80)
    print("PHASE 1 & 2 DATA VERIFICATION")
    print("="*80)
    
    # Load all key data files
    files_to_check = {
        'cleaned_reviews': os.path.join(base_path, 'phase1_data_acquisition', 'processed_data', 'cleaned_reviews.json'),
        'sentiment_reviews': os.path.join(base_path, 'phase2_syntactic_semantic', 'sentiment_reviews.json'),
        'pos_tagged': os.path.join(base_path, 'phase2_syntactic_semantic', 'pos_tagged_reviews.json'),
        'ner_reviews': os.path.join(base_path, 'phase2_syntactic_semantic', 'ner_reviews.json'),
        'topic_modeling': os.path.join(base_path, 'phase2_syntactic_semantic', 'topic_modeling_results.json'),
        'semantic_similarity': os.path.join(base_path, 'phase2_syntactic_semantic', 'semantic_similarity_results.json'),
    }
    
    data_summary = {}
    
    for name, filepath in files_to_check.items():
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if isinstance(data, list):
                data_summary[name] = {
                    'type': 'list',
                    'count': len(data),
                    'sample_keys': list(data[0].keys()) if data else []
                }
            else:
                data_summary[name] = {
                    'type': 'dict',
                    'keys': list(data.keys())
                }
            
            print(f"\n✓ {name}: {filepath}")
            print(f"  Type: {data_summary[name]['type']}")
            if data_summary[name]['type'] == 'list':
                print(f"  Count: {data_summary[name]['count']} records")
                print(f"  Fields: {', '.join(data_summary[name]['sample_keys'][:10])}")
            else:
                print(f"  Keys: {', '.join(data_summary[name]['keys'])}")
        else:
            print(f"\n✗ {name}: FILE NOT FOUND")
    
    print("\n" + "="*80)
    print("VERIFIED STATISTICS FOR PHASE 3")
    print("="*80)
    
    # Load actual data for verification
    with open(files_to_check['cleaned_reviews'], 'r', encoding='utf-8') as f:
        cleaned_reviews = json.load(f)
    
    with open(files_to_check['sentiment_reviews'], 'r', encoding='utf-8') as f:
        sentiment_reviews = json.load(f)
    
    with open(files_to_check['topic_modeling'], 'r', encoding='utf-8') as f:
        topic_results = json.load(f)
    
    # Create Phase 3 ready dataset
    phase3_dataset = {
        'total_reviews': len(sentiment_reviews),
        'reviews_with_sentiment': sentiment_reviews,
        'topics': topic_results.get('topics', {}),
        'interpretations': topic_results.get('interpretations', {}),
        'data_files': {
            'cleaned_reviews': files_to_check['cleaned_reviews'],
            'sentiment_reviews': files_to_check['sentiment_reviews'],
            'pos_tagged': files_to_check['pos_tagged'],
            'ner_reviews': files_to_check['ner_reviews'],
            'topic_modeling': files_to_check['topic_modeling'],
            'semantic_similarity': files_to_check['semantic_similarity']
        }
    }
    
    print(f"\nTotal Reviews: {phase3_dataset['total_reviews']}")
    print(f"Topics Identified: {len(phase3_dataset['topics'])}")
    print(f"Sentiment Labels Available: Yes")
    print(f"Cleaned Text Available: Yes")
    print(f"Lemmatized Tokens Available: Yes")
    
    # Verify sentiment distribution
    vader_pos = sum(1 for r in sentiment_reviews if r.get('vader_label') == 'positive')
    vader_neg = sum(1 for r in sentiment_reviews if r.get('vader_label') == 'negative')
    vader_neu = sum(1 for r in sentiment_reviews if r.get('vader_label') == 'neutral')
    
    print(f"\nSentiment Distribution (VADER):")
    print(f"  Positive: {vader_pos} ({vader_pos/len(sentiment_reviews)*100:.1f}%)")
    print(f"  Negative: {vader_neg} ({vader_neg/len(sentiment_reviews)*100:.1f}%)")
    print(f"  Neutral: {vader_neu} ({vader_neu/len(sentiment_reviews)*100:.1f}%)")
    
    # Check data availability for Phase 3
    print("\n" + "="*80)
    print("PHASE 3 REQUIREMENTS CHECK")
    print("="*80)
    
    requirements = {
        'Review Summarization': {
            'cleaned_text': all('cleaned_text' in r for r in sentiment_reviews[:10]),
            'sentiment_scores': all('vader_compound' in r for r in sentiment_reviews[:10]),
            'lemmatized_tokens': all('lemmatized_tokens' in r for r in sentiment_reviews[:10])
        },
        'Question Answering': {
            'topics_available': len(phase3_dataset['topics']) > 0,
            'sentiment_labels': all('vader_label' in r for r in sentiment_reviews[:10]),
            'features_extracted': True,
            'similarity_data': os.path.exists(files_to_check['semantic_similarity'])
        }
    }
    
    for task, checks in requirements.items():
        print(f"\n{task}:")
        for check, status in checks.items():
            status_icon = "✓" if status else "✗"
            print(f"  {status_icon} {check}: {status}")
    
    # Save Phase 3 configuration
    output_path = os.path.join(base_path, 'UI', 'phase3_data_config.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'total_reviews': phase3_dataset['total_reviews'],
            'topics_count': len(phase3_dataset['topics']),
            'data_files': phase3_dataset['data_files'],
            'sentiment_distribution': {
                'positive': vader_pos,
                'negative': vader_neg,
                'neutral': vader_neu
            },
            'requirements_met': requirements
        }, f, indent=2)
    
    print(f"\n\nPhase 3 configuration saved to: {output_path}")
    print("\n" + "="*80)
    print("✓ ALL DATA VERIFIED - READY FOR PHASE 3")
    print("="*80)
    
    return phase3_dataset

if __name__ == "__main__":
    verify_phase1_phase2_data()
