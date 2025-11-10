# 🎧 boAt Rockerz 450 - Review Analysis for Customer Insights



![Project Status](https://img.shields.io/badge/status-completed-brightgreen)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![NLP](https://img.shields.io/badge/NLP-Classical%20Approach-orange)

A comprehensive Classical NLP pipeline for extracting, cleaning, analyzing, and interpreting customer reviews from Flipkart. This project analyzes **401 unique reviews** using traditional NLP methods (no Transformers).



## 📖 Project Overview



This project performs **comprehensive Natural Language Processing (NLP) analysis** on 401 customer reviews of the **boAt Rockerz 450** headphones scraped from Flipkart. Using classical NLP techniques (non-LLM approach), the system analyzes customer sentiment, extracts insights, generates summaries, and answers customer-oriented questions.



### Key Results  ![All Phases](https://img.shields.io/badge/all_phases-complete-blue)

- ✅ **401 reviews analyzed** (scraped, translated, cleaned)

- ✅ **85.19% LSTM sentiment accuracy** (Bi-LSTM deep learning model)## Project Overview

- ✅ **85% positive sentiment** among customers

- ✅ **5 summarization methods** implemented (TF-IDF, Centroid, Cluster, Sentiment, Aspect)---This project implements a comprehensive NLP pipeline using **traditional (non-Transformer) methods** to analyze customer reviews for the **boAt Rockerz 450** Bluetooth headphones from Flipkart.

- ✅ **10 customer questions** answered with data-driven insights

- ✅ **Interactive dashboards** for all 3 phases



### Technology Stack

- **Web Scraping:** BeautifulSoup4, Requests

- **NLP Libraries:** NLTK, spaCy, Gensim- **Product**: boAt Rockerz 450 Bluetooth Headphones

- **Machine Learning:** scikit-learn, TensorFlow/Keras

- **Sentiment Analysis:** VADER, TextBlob, Bi-LSTMIf you just want to view the results without running the analysis:- **Platform**: Flipkart

- **Vectorization:** TF-IDF, Bag-of-Words, Word2Vec (CBOW)

- **Visualization:** Chart.js, HTML/CSS/JavaScript- **Total Reviews**: 41,000+



---
# 🚀 How to Start UI Dashboard

## Method 1: Using Python Server (Recommended)

### Steps:

1. **Open PowerShell/Terminal**

2. **Navigate to UI folder:**
   ```powershell
   cd .\boat_rockerz_reviews\UI\
   ```

3. **Start the server:**
   ```powershell
   python start_server.py
   ```

4. **Access dashboards:**
   Browser will auto-open. If not, navigate to:
   - Phase 1: http://localhost:8000/UI/phase1.html
   - Phase 2: http://localhost:8000/UI/phase2.html
   - Phase 3: http://localhost:8000/UI/phase3.html
   - **Main Dashboard:** http://localhost:8000/index.html

5. **Stop server:**
   Press `Ctrl + C` in terminal

---

## Method 2: Using index.html (Direct Access)

### Steps:

1. **Navigate to project root:**
   ```powershell
   cd .\boat_rockerz_reviews\
   ```

2. **Open index.html in browser:**
   ```powershell
   start index.html
   ```
   
   **OR** double-click `index.html` file directly

3. **Navigate using the dashboard menu:**
   - Click "Phase 1", "Phase 2", or "Phase 3" buttons
   - View all results in one place

---

## Method 3: Windows Batch File (Quick Launch)

### Steps:

1. **Double-click** `START_DASHBOARDS.bat` in UI folder

2. Server starts automatically and opens browser

---

## Troubleshooting

### Port 8000 Already in Use

**Error:**
```
OSError: [WinError 10048] Only one usage of each socket address...
```

**Solution:**
```powershell
# Kill existing Python processes
Get-Process python | Stop-Process -Force

# Restart server
cd UI
python start_server.py
```

---

## URLs Quick Reference

| Dashboard | URL |
|-----------|-----|
| Main Dashboard | http://localhost:8000/index.html |
| Phase 1 | http://localhost:8000/UI/phase1.html |
| Phase 2 | http://localhost:8000/UI/phase2.html |
| Phase 3 | http://localhost:8000/UI/phase3.html |

---
---


# 🎯 Complete Execution Commands

This guide shows **exact commands** to run the entire project from start to finish.

---

## Prerequisites

### 1. Install Python Dependencies
```powershell
cd .\boat_rockerz_reviews\
pip install -r requirements.txt
```

### 2. Download spaCy Model
```powershell
python -m spacy download en_core_web_sm
```

---

## PHASE 1: Data Acquisition & Preprocessing

### Objective
Scrape 401 reviews, detect language, translate Hindi to English, clean text

### Commands

```powershell
# Navigate to Phase 1 folder
cd .\phase1_data_acquisition\

# Run the scraper
python scraper.py
```

### Expected Output
```
Starting Flipkart scraper...
Scraping page 1/49...
Scraping page 2/49...
...
✓ Scraped 401 reviews
✓ Detected 22 Hindi reviews
✓ Translated 22 reviews to English
✓ Cleaned all reviews (10-step pipeline)
✓ Saved to processed_data/raw_reviews.json
✓ Saved to processed_data/translated_reviews.json
✓ Saved to processed_data/cleaned_reviews.json
```

### Files Created
- `processed_data/raw_reviews.json` (~1.2 MB)
- `processed_data/translated_reviews.json` (~1.3 MB)
- `processed_data/cleaned_reviews.json` (~1.5 MB)

### Runtime
⏱️ ~5-10 minutes

---

## PHASE 2: Syntactic & Semantic Analysis

### Objective
POS tagging, NER, sentiment analysis, topic modeling, semantic similarity

### Navigate to Phase 2
```powershell
cd .\phase2_syntactic_semantic\
```

---

### Step 1: POS Tagging

```powershell
python pos_tagging.py
```

**Expected Output:**
```
Loading cleaned reviews...
✓ Loaded 401 reviews
Performing POS tagging...
✓ Tagged 5,736 tokens
✓ Top tags: NN (32.4%), JJ (12.8%), VBZ (8.9%)
✓ Saved to pos_tagged_reviews.json
```

**Files Created:** `pos_tagged_reviews.json` (~2 MB)  
**Runtime:** ⏱️ ~30 seconds

---

### Step 2: Named Entity Recognition

```powershell
python ner_analysis.py
```

**Expected Output:**
```
Loading cleaned reviews...
✓ Loaded 401 reviews
Extracting named entities...
✓ Extracted 466 entities
✓ Entity types: PRODUCT (156), ORG (89), CARDINAL (67)
✓ Saved to ner_results.json
```

**Files Created:** `ner_results.json` (~150 KB)  
**Runtime:** ⏱️ ~1 minute

---

### Step 3: Sentiment Analysis

```powershell
python sentiment_analysis.py
```

**Expected Output:**
```
Loading cleaned reviews...
✓ Loaded 401 reviews

Running VADER sentiment analysis...
✓ VADER complete: 85.04% positive, 10.72% negative, 4.24% neutral

Running TextBlob sentiment analysis...
✓ TextBlob complete

Training Bi-LSTM model...
Epoch 1/10
9/9 [==============================] - 5s 500ms/step - loss: 0.8234 - accuracy: 0.5893
Epoch 2/10
9/9 [==============================] - 4s 450ms/step - loss: 0.5123 - accuracy: 0.7679
...
Epoch 10/10
9/9 [==============================] - 4s 440ms/step - loss: 0.1234 - accuracy: 0.9571

Testing model...
✓ Test accuracy: 85.19%
✓ Precision: 0.84, Recall: 0.83, F1: 0.83

✓ Saved to sentiment_reviews.json
✓ Saved model to lstm_sentiment_model.h5
✓ Saved tokenizer to sentiment_tokenizer.pkl
```

**Files Created:**
- `sentiment_reviews.json` (~1.8 MB)
- `lstm_sentiment_model.h5` (~2.5 MB)
- `sentiment_tokenizer.pkl` (~50 KB)

**Runtime:** ⏱️ ~3-5 minutes

---

### Step 4: Topic Modeling

```powershell
python topic_modeling.py
```

**Expected Output:**
```
Loading cleaned reviews...
✓ Loaded 401 reviews

Running LSA topic modeling...
✓ Identified 5 topics
✓ Variance explained: 11.8%

Topic 0: Overall Experience
  Keywords: good, product, sound, quality, nice, headphone, bass, battery, price, boat

Topic 1: Value for Money
  Keywords: price, value, money, worth, budget, range, best, product, good, quality
...

✓ Saved to topic_modeling_results.json
```

**Files Created:** `topic_modeling_results.json` (~200 KB)  
**Runtime:** ⏱️ ~20 seconds

---

### Step 5: Semantic Similarity

```powershell
python semantic_similarity.py
```

**Expected Output:**
```
Loading cleaned reviews...
✓ Loaded 401 reviews

Creating Bag-of-Words representation...
✓ BoW matrix: (401, 2000)
✓ Saved bow_matrix.npy
✓ Saved bow_vectorizer.pkl

Creating TF-IDF representation...
✓ TF-IDF matrix: (401, 2000)
✓ Saved tfidf_matrix.npy
✓ Saved tfidf_vectorizer.pkl
✓ Saved tfidf_word_vectorizer.pkl

Training Word2Vec CBOW model...
✓ Vocabulary size: 473 words
✓ Vector dimensions: 100
✓ Saved word2vec_model.bin

Computing similarity matrices...
✓ BoW similarity computed
✓ TF-IDF similarity computed
✓ Word2Vec similarity computed

✓ Saved to semantic_similarity_results.json
```

**Files Created:**
- `semantic_similarity_results.json` (~100 KB)
- `word2vec_model.bin` (~15 MB)
- `bow_matrix.npy` (~500 KB)
- `tfidf_matrix.npy` (~800 KB)
- `bow_vectorizer.pkl` (~100 KB)
- `tfidf_vectorizer.pkl` (~150 KB)
- `tfidf_word_vectorizer.pkl` (~120 KB)

**Runtime:** ⏱️ ~1-2 minutes

---

### Run All Phase 2 Scripts at Once

```powershell
cd .\phase2_syntactic_semantic\

python pos_tagging.py ; python ner_analysis.py ; python sentiment_analysis.py ; python topic_modeling.py ; python semantic_similarity.py
```

**Total Phase 2 Runtime:** ⏱️ ~6-9 minutes

---

## PHASE 3: Advanced Analysis

### Objective
Review summarization (5 methods) and customer-oriented question answering

### Navigate to Phase 3
```powershell
cd .\phase3_advanced_analysis\
```

---

### Step 1: Review Summarization

```powershell
python review_summarizer.py
```

**Expected Output:**
```
Loading reviews...
✓ Loaded 401 reviews from sentiment_reviews.json
✓ Extracted 660 sentences

Generating TF-IDF summary...
✓ Top 5 sentences selected (highest scores: 5.87, 5.53, 5.23)

Generating Centroid summary...
✓ 5 representative sentences selected (avg similarity: 0.62)

Generating Cluster summary...
✓ K-Means clustering complete (5 clusters)
✓ Representative sentence per cluster selected

Generating Sentiment highlights...
✓ Top 3 positive reviews (sentiment: 0.999, 0.996, 0.996)
✓ Top 3 negative reviews (sentiment: -0.931, -0.931, -0.931)

Generating Aspect summary...
✓ Sound Quality: 286 mentions (71.3%)
✓ Battery Life: 110 mentions (27.4%)
✓ Comfort & Design: 214 mentions (53.4%)
✓ Connectivity: 44 mentions (11.0%)
✓ Value for Money: 97 mentions (24.2%)
✓ Build Quality: 184 mentions (45.9%)

✓ Saved to review_summaries.json
✓ Saved to summary_report.txt
```

**Files Created:**
- `review_summaries.json` (~300 KB)
- `summary_report.txt` (~50 KB)

**Runtime:** ⏱️ ~1 minute

---

### Step 2: Customer-Oriented Question Answering

```powershell
python question_answering_v2.py
```

**Expected Output:**
```
Loading data...
✓ Loaded 401 reviews from sentiment_reviews.json
✓ Loaded 5 topics from topic_modeling_results.json
✓ Extracted 726 sentences for TF-IDF retrieval

Answering customer questions...

Q1: Is the battery life good?
✓ 100 mentions (24.9%), sentiment: 0.647 (Positive)
✓ Answer synthesized with sample quotes

Q2: Does it support fast charging?
✓ <3 mentions, not commonly mentioned
✓ Answer synthesized

Q3: Is it durable?
✓ 166 mentions (41.4%), sentiment: 0.610 (Positive)
✓ Concern: Breaking after 1-2 months
✓ Answer synthesized

Q4: How is the sound quality?
✓ 230 mentions (57.4%), sentiment: 0.601 (Positive)
✓ Strongest point identified
✓ Answer synthesized

Q5: Is it comfortable to wear?
✓ 82 mentions (20.4%), sentiment: 0.528 (Mixed)
✓ Concern: Ear pain after 3-4 hours
✓ Answer synthesized

Q6: Is it worth the price?
✓ 92 mentions (22.9%), sentiment: 0.683 (Very Positive)
✓ Excellent value for money
✓ Answer synthesized

Q7: How is the bass quality?
✓ 117 mentions (29.2%), sentiment: 0.706 (Very Positive)
✓ Highly praised feature
✓ Answer synthesized

Q8: Does it work with aux cable?
✓ 32 mentions, confirmed support
✓ Answer synthesized

Q9: Is the build quality good?
✓ 163 mentions, sentiment: 0.614 (Positive)
✓ Major concern: Breaking easily
✓ Answer synthesized

Q10: How is the bluetooth connectivity?
✓ 37 mentions, sentiment: 0.700 (Very Positive)
✓ Generally good, smooth pairing
✓ Answer synthesized

✓ Saved to qa_customer_oriented.json
✓ Saved to qa_customer_report.txt
```

**Files Created:**
- `qa_customer_oriented.json` (~80 KB)
- `qa_customer_report.txt` (~40 KB)

**Runtime:** ⏱️ ~30 seconds

---

### Run All Phase 3 Scripts at Once

```powershell
cd .\phase3_advanced_analysis\

python review_summarizer.py ; python question_answering_v2.py
```

**Total Phase 3 Runtime:** ⏱️ ~1.5 minutes

---

## View Results in UI

### Start Dashboard Server

```powershell
cd .\UI\
python start_server.py
```

**OR** open index.html directly:

```powershell
start index.html
```

### Access Dashboards
- Main Dashboard: http://localhost:8000/index.html
- Phase 1: http://localhost:8000/UI/phase1.html
- Phase 2: http://localhost:8000/UI/phase2.html
- Phase 3: http://localhost:8000/UI/phase3.html

---

## Complete End-to-End Execution

Run all phases sequentially:

```powershell
# Navigate to project root
cd .\boat_rockerz_reviews\

# Install dependencies (one-time)
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Phase 1
cd phase1_data_acquisition
python scraper.py

# Phase 2
cd ..\phase2_syntactic_semantic
python pos_tagging.py
python ner_analysis.py
python sentiment_analysis.py
python topic_modeling.py
python semantic_similarity.py

# Phase 3
cd ..\phase3_advanced_analysis
python review_summarizer.py
python question_answering_v2.py

# Start UI
cd ..\UI
python start_server.py
```

---

## Execution Time Summary

| Phase | Steps | Total Time |
|-------|-------|------------|
| Setup | Install dependencies + spaCy | ~2-3 minutes |
| Phase 1 | Scraping + translation + cleaning | ~5-10 minutes |
| Phase 2 | 5 scripts (POS, NER, sentiment, topics, similarity) | ~6-9 minutes |
| Phase 3 | 2 scripts (summarization + Q&A) | ~1.5 minutes |
| **Total** | **End-to-end** | **~15-25 minutes** |

---

## Troubleshooting Commands

### Check if files were created

```powershell
# Phase 1 outputs
Test-Path "phase1_data_acquisition\processed_data\cleaned_reviews.json"

# Phase 2 outputs
Test-Path "phase2_syntactic_semantic\sentiment_reviews.json"
Test-Path "phase2_syntactic_semantic\lstm_sentiment_model.h5"

# Phase 3 outputs
Test-Path "phase3_advanced_analysis\qa_customer_oriented.json"
```

### Re-run specific phase if error occurs

```powershell
# If Phase 2 fails, re-run specific script
cd phase2_syntactic_semantic
python sentiment_analysis.py

# If Phase 3 fails
cd phase3_advanced_analysis
python question_answering_v2.py
```

### Clear Python cache before re-running

```powershell
# Remove cache files
Get-ChildItem -Recurse -Filter "__pycache__" | Remove-Item -Recurse -Force
Get-ChildItem -Recurse -Filter "*.pyc" | Remove-Item -Force
```

---

## Verification Checklist

After running all phases, verify these files exist:

✅ Phase 1:
- [ ] `phase1_data_acquisition/processed_data/cleaned_reviews.json`

✅ Phase 2:
- [ ] `phase2_syntactic_semantic/sentiment_reviews.json`
- [ ] `phase2_syntactic_semantic/lstm_sentiment_model.h5`
- [ ] `phase2_syntactic_semantic/word2vec_model.bin`
- [ ] `phase2_syntactic_semantic/tfidf_vectorizer.pkl`

✅ Phase 3:
- [ ] `phase3_advanced_analysis/review_summaries.json`
- [ ] `phase3_advanced_analysis/qa_customer_oriented.json`

✅ All files present? Project complete! 🎉

---

**Last Updated:** November 10, 2025  
**Total Commands:** ~15 main commands  
**Total Runtime:** ~15-25 minutes (fresh start)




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

