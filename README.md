# SMS Spam Classifier

Welcome to the **SMS Spam Classifier** project! This repository hosts an end-to-end Machine Learning project designed to classify SMS messages as either **Ham** (legitimate) or **Spam**. It demonstrates the complete data science lifecycle, from data cleaning to model deployment.

<p align="center">
  <img src="assets/landing page.png" alt="Landing Page" width="700">
</p>

## Methodology

The project follows a structured approach to ensure a robust and accurate model:

1. **Data Cleaning**
   - Handled missing values and duplicate entries
   - Fixed data encoding issues

2. **Exploratory Data Analysis (EDA)**
   - Analyzed the distribution of target variables (Spam vs. Ham)
   - Investigated message lengths and their correlation with spam
   - Visualized frequent words using word clouds

3. **Text Preprocessing**
   - **Lowercasing**: Converted all text to lowercase for consistency
   - **Tokenization**: Split text into individual words
   - **Special Character Removal**: Removed alphanumeric characters
   - **Stop Word Removal**: Eliminated common words (e.g., "is", "the") that typically do not add predictive value
   - **Stemming**: Reduced words to their root form (e.g., "dancing" → "danc")

4. **Model Building**
   - Vectorized text data using **TF-IDF**
   - Experimented with multiple algorithms:
     - Naive Bayes (**Gaussian, Multinomial, Bernoulli**)
     - **Support Vector Machines (SVM)**
     - **Decision Trees**
     - **K-Nearest Neighbors (KNN)**
     - Ensemble methods:
       - **Random Forest**
       - **AdaBoost**
       - **Bagging**
       - **ExtraTrees**
       - **Gradient Boosting**
       - **XGBoost**

5. **Model Improvement**
   - Implemented **Voting Classifier** and **Stacking Classifier** to combine the strengths of the best-performing models

## Insights and Visualizations

### 1. Class Distribution
The dataset is imbalanced, with a significantly higher number of legitimate messages compared to spam.

<p align="center">
  <img src="assets/ham vs spam.png" alt="Class Distribution" width="500">
</p>

### 2. Message Length Analysis
An important insight from EDA is that **spam messages tend to be longer** than ham messages. This proved to be a valuable feature for classification.

<p align="center">
  <img src="assets/message length distribution.png" alt="Message Length Distribution" width="600">
</p>

### 3. Word Clouds
Visualizing the most frequent words gives a clear distinction between the two classes.

**Most Frequent Words in Legitimate Messages (Ham):**

<p align="center">
  <img src="assets/most frequent ham words.png" alt="Ham Word Cloud" width="600">
</p>

**Most Frequent Words in Spam Messages:**

<p align="center">
  <img src="assets/most frequent spam words.png" alt="Spam Word Cloud" width="600">
</p>

## Model Performance

Precision is critical in spam detection because we want to avoid classifying a legitimate message as spam (false positives).

<p align="center">
  <img src="assets/model precision comparison.png" alt="Model Precision Comparison" width="700">
</p>

---

## Author
**Haarit Maheta**