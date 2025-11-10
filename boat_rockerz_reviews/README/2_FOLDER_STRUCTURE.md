# 📁 Complete Folder Structure & File Usage

## Project Root Structure

```
boat_rockerz_reviews/
│
├── index.html                          # 🌐 Main landing page with navigation to all phases
├── requirements.txt                    # 📦 Python dependencies list
│
├── phase1_data_acquisition/          # PHASE 1: Web Scraping & Cleaning
├── phase2_syntactic_semantic/        # PHASE 2: NLP Analysis
├── phase3_advanced_analysis/         # PHASE 3: Summarization & Q&A
└── UI/                               # Web Dashboards
```

---

## PHASE 1: Data Acquisition & Preprocessing

### 📂 Folder: `phase1_data_acquisition/`

```
phase1_data_acquisition/
│
├── scraper.py                         # 🐍 Main script
│   ├── Uses: BeautifulSoup4, requests, langdetect, deep-translator, NLTK
│   ├── Functions: scrape_reviews(), detect_language(), translate_text(), clean_text()
│   └── Runtime: ~5-10 minutes for 401 reviews
│
├── processed_data/
│   ├── raw_reviews.json               # ✅ USED - 401 scraped reviews
│   │   └── Size: ~1.2 MB
│   │
│   ├── translated_reviews.json        # ✅ USED - After Hindi→English translation
│   │   └── Size: ~1.3 MB
│   │
│   └── cleaned_reviews.json           # ✅ USED - Final cleaned data (24 columns)
│       ├── Size: ~1.5 MB
│       └── Used by: ALL Phase 2 scripts
│
└── PHASE1_SUMMARY.md                  # 📝 Phase 1 report
```

### Key Output: `cleaned_reviews.json`
**Purpose:** Primary dataset for all subsequent analysis  
**Columns:** rating, title, comment, cleaned_text, lemmatized_tokens, token_count, etc.  
**Used by:** pos_tagging.py, ner_analysis.py, sentiment_analysis.py, topic_modeling.py, semantic_similarity.py

---

## PHASE 2: Syntactic & Semantic Analysis

### 📂 Folder: `phase2_syntactic_semantic/`

```
phase2_syntactic_semantic/
│
├── pos_tagging.py                     # 🐍 POS tagging script
│   └── Output: pos_tagged_reviews.json
│
├── ner_analysis.py                    # 🐍 Named Entity Recognition
│   └── Output: ner_results.json
│
├── sentiment_analysis.py              # 🐍 Sentiment analysis (3 methods)
│   └── Outputs: sentiment_reviews.json, lstm_sentiment_model.h5, sentiment_tokenizer.pkl
│
├── topic_modeling.py                  # 🐍 LSA topic modeling
│   └── Output: topic_modeling_results.json
│
├── semantic_similarity.py             # 🐍 Vector representations
│   └── Outputs: semantic_similarity_results.json, word2vec_model.bin,
│                bow_matrix.npy, tfidf_matrix.npy, bow_vectorizer.pkl,
│                tfidf_vectorizer.pkl, tfidf_word_vectorizer.pkl
│
├── pos_tagged_reviews.json            # ✅ USED by UI - phase2.html
│   ├── Purpose: Display POS tag distribution
│   └── Size: ~2 MB
│
├── ner_results.json                   # ✅ USED by UI - phase2.html
│   ├── Purpose: Display entity types and counts
│   └── Size: ~150 KB
│
├── sentiment_reviews.json             # ✅ USED by Phase 3 - PRIMARY DATA SOURCE
│   ├── Purpose: Contains VADER, TextBlob, LSTM sentiment scores
│   ├── Used by: question_answering_v2.py, review_summarizer.py
│   └── Size: ~1.8 MB
│
├── lstm_sentiment_model.h5            # 🤖 USED - Trained Bi-LSTM model
│   ├── Purpose: Deep learning sentiment classifier
│   ├── Format: Keras HDF5 model file
│   ├── Accuracy: 85.19% on test set
│   ├── How to use: keras.models.load_model('lstm_sentiment_model.h5')
│   └── Size: ~2.5 MB
│
├── sentiment_tokenizer.pkl            # 🔧 USED with lstm_sentiment_model.h5
│   ├── Purpose: Word→number mapping for LSTM preprocessing
│   ├── Format: Python pickle (Keras Tokenizer object)
│   ├── Vocabulary: ~2,000 unique words
│   ├── How to use: pickle.load() then texts_to_sequences()
│   └── Size: ~50 KB
│
├── topic_modeling_results.json        # ✅ USED by UI - phase2.html, phase3.html
│   ├── Purpose: 5 LSA topics with keywords
│   ├── Used by: Topic radar charts
│   └── Size: ~200 KB
│
├── semantic_similarity_results.json   # ✅ USED by UI - phase2.html
│   ├── Purpose: Most/least similar review pairs
│   └── Size: ~100 KB
│
├── word2vec_model.bin                 # 🧠 USED - Word2Vec CBOW embeddings
│   ├── Purpose: 100D word vectors for semantic similarity
│   ├── Format: Gensim binary model
│   ├── Vocabulary: 473 unique words
│   ├── How to use: Word2Vec.load('word2vec_model.bin')
│   ├── Example: model.wv['sound'] → 100D vector
│   └── Size: ~15 MB
│
├── bow_matrix.npy                     # 📊 USED - Bag-of-Words matrix
│   ├── Purpose: Pre-computed word count vectors (fast loading)
│   ├── Format: NumPy binary array
│   ├── Shape: (401 reviews, ~2000 words)
│   ├── How to use: np.load('bow_matrix.npy')
│   └── Size: ~500 KB
│
├── tfidf_matrix.npy                   # 📊 USED - TF-IDF matrix
│   ├── Purpose: Pre-computed TF-IDF vectors (fast loading)
│   ├── Format: NumPy binary array
│   ├── Shape: (401 reviews, ~2000 terms)
│   ├── Used by: Similarity calculations, clustering
│   ├── How to use: np.load('tfidf_matrix.npy')
│   └── Size: ~800 KB
│
├── bow_vectorizer.pkl                 # 🔧 USED - BoW transformer
│   ├── Purpose: Transform new text → word count vectors
│   ├── Format: sklearn CountVectorizer (pickle)
│   ├── How to use: pickle.load() then transform(['new text'])
│   └── Size: ~100 KB
│
├── tfidf_vectorizer.pkl               # 🔧 USED - TF-IDF transformer
│   ├── Purpose: Transform new text → TF-IDF vectors
│   ├── Format: sklearn TfidfVectorizer (pickle)
│   ├── Used by: question_answering_v2.py for retrieval
│   ├── How to use: pickle.load() then transform(['new text'])
│   └── Size: ~150 KB
│
├── tfidf_word_vectorizer.pkl          # 🔧 USED - Word-level TF-IDF
│   ├── Purpose: Analyze individual word importance
│   ├── Format: sklearn TfidfVectorizer (pickle)
│   └── Size: ~120 KB
│
└── PHASE2_SUMMARY.md                  # 📝 Phase 2 report
```

### Why Different File Formats?

#### .h5 (HDF5) - Deep Learning Models
- **What:** Hierarchical Data Format for neural networks
- **Why:** Stores model architecture + weights + optimizer in single file
- **Used for:** `lstm_sentiment_model.h5`
- **Advantage:** Industry standard, portable, includes full model

#### .pkl (Pickle) - Python Objects
- **What:** Python serialization format
- **Why:** Preserves exact object state (vectorizers, tokenizers)
- **Used for:** `sentiment_tokenizer.pkl`, `*_vectorizer.pkl`
- **Advantage:** Fast, maintains object methods and attributes

#### .npy (NumPy) - Numerical Arrays
- **What:** Binary format for matrices/arrays
- **Why:** 10-100x faster loading than computing from scratch
- **Used for:** `bow_matrix.npy`, `tfidf_matrix.npy`
- **Advantage:** Speed! Computing TF-IDF takes 2-3 sec, loading takes 0.1 sec

#### .bin (Binary) - Model-Specific
- **What:** Framework-specific binary format
- **Why:** Efficient storage for word embeddings
- **Used for:** `word2vec_model.bin`
- **Advantage:** Optimized for Gensim, smaller size than text format

---

## PHASE 3: Advanced Analysis

### 📂 Folder: `phase3_advanced_analysis/`

```
phase3_advanced_analysis/
│
├── review_summarizer.py               # 🐍 5-method summarization
│   ├── Methods: TF-IDF, Centroid, Cluster, Sentiment, Aspect
│   └── Outputs: review_summaries.json, summary_report.txt
│
├── question_answering_v2.py           # 🐍 Customer-oriented Q&A (PRIMARY)
│   ├── Questions: 10 customer-focused questions
│   └── Outputs: qa_customer_oriented.json, qa_customer_report.txt
│
├── question_answering.py              # ⚠️ DEPRECATED (see 3_REDUNDANT_FILES.md)
│
├── review_summaries.json              # ✅ USED by UI - phase3.html
│   ├── Purpose: All 5 summarization outputs
│   ├── Sections: tfidf_summary, centroid_summary, cluster_summary,
│   │            sentiment_summary, aspect_summary
│   └── Size: ~300 KB
│
├── summary_report.txt                 # ✅ USED - Human-readable summaries
│   └── Size: ~50 KB
│
├── qa_customer_oriented.json          # ✅ USED by UI - phase3.html (PRIMARY)
│   ├── Purpose: Customer Q&A with synthesized answers
│   ├── Questions: 10 customer-oriented questions
│   └── Size: ~80 KB
│
├── qa_customer_report.txt             # ✅ USED - Human-readable Q&A
│   └── Size: ~40 KB
│
├── qa_results.json                    # ⚠️ DEPRECATED (see 3_REDUNDANT_FILES.md)
│
└── PHASE3_SUMMARY.md                  # 📝 Phase 3 report
```

---

## UI: Interactive Dashboards

### 📂 Folder: `UI/`

```
UI/
│
├── start_server.py                    # 🚀 HTTP server script
│   ├── Port: 8000
│   ├── Features: CORS headers, auto-browser open
│   └── Command: python start_server.py
│
├── START_DASHBOARDS.bat               # 💻 Windows batch file (quick launch)
│   └── Double-click to start server
│
├── phase1.html                        # 🌐 USED - Phase 1 Dashboard
│   ├── Displays: Review stats, language chart, rating distribution
│   ├── Data source: phase1_stats.json
│   └── Size: ~50 KB
│
├── phase2.html                        # 🌐 USED - Phase 2 Dashboard
│   ├── Displays: POS tags, NER, sentiment, topics, similarity
│   ├── Data source: phase2_stats.json
│   └── Size: ~60 KB
│
├── phase3.html                        # 🌐 USED - Phase 3 Dashboard (MAIN)
│   ├── Displays: 5 summaries, customer Q&A, feature charts
│   ├── Data sources: review_summaries.json, qa_customer_oriented.json
│   └── Size: ~70 KB
│
├── phase1_stats.json                  # ✅ USED by phase1.html
│   └── Size: ~5 KB
│
├── phase2_stats.json                  # ✅ USED by phase2.html
│   └── Size: ~8 KB
│
└── phase3_data_config.json            # ✅ USED by phase3.html
    └── Size: ~3 KB
```

---

## File Dependencies Flow

```
PHASE 1
cleaned_reviews.json
    ↓
    ├─→ pos_tagging.py → pos_tagged_reviews.json
    ├─→ ner_analysis.py → ner_results.json
    ├─→ sentiment_analysis.py → sentiment_reviews.json + lstm_sentiment_model.h5 + sentiment_tokenizer.pkl
    ├─→ topic_modeling.py → topic_modeling_results.json
    └─→ semantic_similarity.py → word2vec_model.bin + bow_matrix.npy + tfidf_matrix.npy
                                  + bow_vectorizer.pkl + tfidf_vectorizer.pkl

PHASE 2
sentiment_reviews.json (PRIMARY DATA SOURCE)
    ↓
    ├─→ review_summarizer.py → review_summaries.json
    └─→ question_answering_v2.py → qa_customer_oriented.json

PHASE 3
review_summaries.json + qa_customer_oriented.json
    ↓
    └─→ phase3.html (displays results)
```

---

## Storage Breakdown

| Phase | JSON Files | Binary Files (.h5, .pkl, .npy, .bin) | Total Size |
|-------|-----------|--------------------------------------|------------|
| Phase 1 | 3 files (~4 MB) | 0 | ~4 MB |
| Phase 2 | 4 files (~4 MB) | 7 files (~19 MB) | ~23 MB |
| Phase 3 | 2 files (~0.4 MB) | 0 | ~0.4 MB |
| UI | 3 files (~0.02 MB) | 0 | ~0.02 MB |
| **Total** | **12 files** | **7 files** | **~27.5 MB** |

---

## Quick File Finder

### "Where is the file for...?"

| Need | File Location |
|------|--------------|
| Raw scraped reviews | `phase1_data_acquisition/processed_data/raw_reviews.json` |
| Cleaned reviews | `phase1_data_acquisition/processed_data/cleaned_reviews.json` |
| Sentiment scores | `phase2_syntactic_semantic/sentiment_reviews.json` |
| LSTM model | `phase2_syntactic_semantic/lstm_sentiment_model.h5` |
| Word2Vec embeddings | `phase2_syntactic_semantic/word2vec_model.bin` |
| TF-IDF vectors | `phase2_syntactic_semantic/tfidf_matrix.npy` |
| Topic keywords | `phase2_syntactic_semantic/topic_modeling_results.json` |
| Review summaries | `phase3_advanced_analysis/review_summaries.json` |
| Customer Q&A | `phase3_advanced_analysis/qa_customer_oriented.json` |

---

**Last Updated:** November 10, 2025  
**Total Files:** 35+ files (scripts, data, models, dashboards)
