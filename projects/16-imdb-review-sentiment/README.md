# Film Junky Union: detecting negative movie reviews

*NLP · Text classification*

## Business question

Film Junky Union wants to filter and categorize movie reviews automatically. Train a model that detects negative reviews with an F1 score of at least 0.85.

## Data

About 47,000 IMDB reviews with their polarity label and a predefined train/test split (`imdb_reviews.tsv`).

> **Note:** the data file (`imdb_reviews.tsv`) is not included in this repository. It is the course-provided file, derived from the Large Movie Review Dataset (Maas et al., 2011).

## Approach

1. Explored class balance and review distribution across years and ratings.
2. Checked for leakage: train and test use different movies (only one overlaps), and the rating, which defines the label, is never used as a feature.
3. Normalized the text and vectorized it with TF-IDF (unigrams and bigrams).
4. Chose hyperparameters with 3-fold cross-validation grouped by movie, fitting TF-IDF inside each fold; the test set was used only once.
5. Compared a constant baseline, logistic regression, Naive Bayes and LightGBM with one shared evaluation routine, a paired bootstrap for the differences and an error analysis by rating and review length.

## Results

| Model | Test F1 |
|---|---|
| **TF-IDF + logistic regression** | **0.889** (95% CI: 0.885 to 0.894) |
| TF-IDF + LightGBM | 0.871 |
| TF-IDF + Naive Bayes | 0.852 |
| Constant baseline | 0.00 |

- **TF-IDF + logistic regression** reaches **F1 = 0.889** and ROC AUC = 0.957 on the test set, above the 0.85 target even at the lower end of its confidence interval.
- Its advantage is real: in a paired bootstrap it beats LightGBM by 0.018 F1 (95% CI: 0.014 to 0.022). It also trains in seconds and is interpretable.
- Errors concentrate on lukewarm reviews: 21% error for ratings of 4 or 7, against 6% for ratings of 1 or 10. Review length barely matters.
- Reviews written by hand show the weak spot of TF-IDF: negations ("I didn't expect the reboot to be so good" is classified as negative). Next steps: sentence embeddings from a pretrained language model, and routing uncertain reviews to a human.

![Model comparison](images/model_comparison.png)

![Error rate by rating and review length](images/error_analysis.png)

![Most influential terms](images/top_terms.png)

## Tools

pandas, scikit-learn, LightGBM, Matplotlib

## How to run

```bash
pip install -r ../../requirements.txt
jupyter notebook notebook.ipynb
```

The notebook is written in Spanish and is saved with all its outputs, so it can be read on GitHub without running it. Running it again needs the course data in a `data/` folder next to it, which is not included in this repository.
