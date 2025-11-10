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
