# ⚠️ Redundant & Unused Files

This document lists files that are **NOT currently used** in the project but may exist in your workspace.

---

## DEPRECATED Files (Old Versions)

### 1. `phase3_advanced_analysis/question_answering.py`
**Status:** ⛔ DEPRECATED  
**Replaced by:** `question_answering_v2.py`  
**Reason:** Original version had data-focused questions ("How many reviews?") instead of customer-oriented questions ("Is the battery life good?")  
**Action:** Can be deleted or kept for reference

### 2. `phase3_advanced_analysis/qa_results.json`
**Status:** ⛔ DEPRECATED  
**Replaced by:** `qa_customer_oriented.json`  
**Reason:** Output from old question_answering.py, not PRD-compliant  
**Action:** Can be deleted - not used by UI

---

## Optional/Legacy Files

### 3. `data/` folder (if exists)
**Status:** ⚠️ LEGACY  
**Reason:** Old data folder from initial scraping attempts  
**Current location:** `phase1_data_acquisition/processed_data/`  
**Action:** Can be deleted if empty or contains duplicate data

### 4. `phase1_data_acquisition/README.md` (if exists)
**Status:** ⚠️ OPTIONAL  
**Reason:** Old phase-specific readme  
**Replaced by:** Main README and README/ folder structure  
**Action:** Can be kept for phase-specific notes or deleted

### 5. `scraper.py` in root folder (if exists)
**Status:** ⚠️ DUPLICATE  
**Correct location:** `phase1_data_acquisition/scraper.py`  
**Action:** Delete if exists in root

---

## Temporary/Cache Files (May Appear)

### 6. `__pycache__/` folders
**Status:** 🗑️ TEMPORARY  
**Reason:** Python bytecode cache  
**Action:** Safe to delete, will be regenerated

### 7. `.ipynb_checkpoints/` folders
**Status:** 🗑️ TEMPORARY  
**Reason:** Jupyter notebook checkpoints  
**Action:** Safe to delete if not using notebooks

### 8. `*.pyc` files
**Status:** 🗑️ TEMPORARY  
**Reason:** Compiled Python files  
**Action:** Safe to delete

---

## Model Training Artifacts (Optional)

### 9. Sentiment model training logs (if exists)
**Files:** `training_history.json`, `model_checkpoint_*.h5`  
**Status:** ⚠️ OPTIONAL  
**Reason:** Intermediate training checkpoints  
**Keep:** Only final `lstm_sentiment_model.h5`  
**Action:** Delete intermediate checkpoints

### 10. Word2Vec training files (if exists)
**Files:** `word2vec_model.bin.trainables.syn1neg.npy`, `word2vec_model.bin.wv.vectors.npy`  
**Status:** ⚠️ OPTIONAL  
**Reason:** Additional Word2Vec components (rarely needed)  
**Keep:** Only `word2vec_model.bin`  
**Action:** Can delete additional files

---

## Unused Alternative Implementations

### 11. Alternative vectorizer files (if created during testing)
**Files:** 
- `count_vectorizer.pkl` (if different from `bow_vectorizer.pkl`)
- `tfidf_sentence_vectorizer.pkl` (if exists separately)

**Status:** ⚠️ OPTIONAL  
**Reason:** Testing different configurations  
**Action:** Keep only the ones actually used by scripts

---

## Testing/Debug Files

### 12. `test_*.py` files
**Status:** ⚠️ OPTIONAL  
**Reason:** Unit tests or debugging scripts  
**Action:** Keep if actively developing, delete if not needed

### 13. `debug_output.txt`, `error_log.txt`
**Status:** 🗑️ TEMPORARY  
**Reason:** Debug/error logs  
**Action:** Safe to delete after debugging

---

## Clean-Up Commands

### Remove Python Cache Files
```powershell
# Navigate to project root
cd "c:\Users\DELL\Desktop\New folder (5)\boat_rockerz_reviews"

# Remove __pycache__ folders
Get-ChildItem -Path . -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force

# Remove .pyc files
Get-ChildItem -Path . -Recurse -Filter "*.pyc" | Remove-Item -Force
```

### Remove Deprecated Phase 3 Files
```powershell
cd "c:\Users\DELL\Desktop\New folder (5)\boat_rockerz_reviews\phase3_advanced_analysis"

# Delete old Q&A files (if you're sure you don't need them)
Remove-Item question_answering.py -ErrorAction SilentlyContinue
Remove-Item qa_results.json -ErrorAction SilentlyContinue
```

### Remove Legacy Data Folder (if empty)
```powershell
cd "c:\Users\DELL\Desktop\New folder (5)\boat_rockerz_reviews"

# Only if data/ folder is empty or has duplicates
Remove-Item -Path data -Recurse -Force -ErrorAction SilentlyContinue
```

---

## Files You MUST Keep (Do NOT Delete)

✅ **Phase 1:**
- `cleaned_reviews.json` - Required by ALL Phase 2 scripts

✅ **Phase 2:**
- `sentiment_reviews.json` - Required by Phase 3
- `lstm_sentiment_model.h5` - Trained model
- `sentiment_tokenizer.pkl` - Required with LSTM model
- `word2vec_model.bin` - Word embeddings
- `tfidf_vectorizer.pkl` - Used by question answering
- `bow_matrix.npy`, `tfidf_matrix.npy` - Pre-computed vectors
- `pos_tagged_reviews.json`, `ner_results.json`, `topic_modeling_results.json` - Used by UI

✅ **Phase 3:**
- `qa_customer_oriented.json` - Used by phase3.html
- `review_summaries.json` - Used by phase3.html

✅ **UI:**
- All `.html` files
- All `*_stats.json` files
- `start_server.py`

---

## Safe-to-Delete Summary

| File/Folder | Safe to Delete? | Impact |
|-------------|----------------|--------|
| `__pycache__/` | ✅ Yes | None - will regenerate |
| `*.pyc` | ✅ Yes | None - will regenerate |
| `question_answering.py` | ✅ Yes | None - deprecated |
| `qa_results.json` | ✅ Yes | None - not used by UI |
| `data/` folder (if duplicate) | ✅ Yes | None - use phase1 folder |
| `test_*.py` | ⚠️ Maybe | Lose testing scripts |
| `*_checkpoint_*.h5` | ⚠️ Maybe | Lose training history |
| Any file in "MUST Keep" list | ❌ NO | Project will break! |

---

## Disk Space Optimization

Current storage by category:

| Category | Size | Can Reduce? |
|----------|------|-------------|
| JSON Data | ~8 MB | ❌ No - all needed |
| Python Scripts | ~0.5 MB | ❌ No - all needed |
| Models (.h5, .bin) | ~17.5 MB | ❌ No - trained models |
| Matrices (.npy) | ~1.3 MB | ⚠️ Yes - can regenerate |
| Vectorizers (.pkl) | ~0.5 MB | ❌ No - used by scripts |
| HTML/UI | ~0.2 MB | ❌ No - dashboards |
| **Cache/Temp** | ~1-5 MB | ✅ Yes - safe to delete |
| **Deprecated** | ~0.1 MB | ✅ Yes - not used |

**Total Project:** ~27.5 MB (clean)  
**After removing cache/deprecated:** ~26 MB

---

**Note:** Always keep backups before deleting files. If unsure, move files to a `backup/` folder instead of deleting.

**Last Updated:** November 10, 2025
