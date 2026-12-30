# Customer Review Sentiment Analysis using NLP and LSTM

## Project Information

- Course: Data Science (DS)
- Module: 5
- Assignment: 11
- Project Title: Customer Review Sentiment Analysis using NLP and LSTM

## Problem Statement

Organizations receive a large number of customer reviews online. Manually analyzing these reviews is time-consuming.

The objective of this project is to build an NLP-based deep learning model using LSTM to classify reviews as positive or negative.

## Dataset

- Dataset Name: IMDB Movie Reviews
- Dataset Source: Keras Built-in Dataset
- Total Reviews: 50,000
- Training Samples: 25,000
- Testing Samples: 25,000
- 0 = Negative Sentiment
- 1 = Positive Sentiment

### Example

| Review | Sentiment |
|---|---|
| The movie was amazing and excellent | Positive |
| The movie was boring and disappointing | Negative |

## Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- Pandas
- Scikit-learn
- Matplotlib

# Task 1 – Text Data Preparation

## Objective

Prepare the text dataset for model training.

## Steps

### 1. Load Dataset

Load the IMDB dataset using Keras.

### 2. Text Cleaning

Remove unwanted characters, HTML tags and punctuation.

### 3. Tokenization

Split sentences into individual words.

### 4. Stopword Removal

Remove common words such as "the", "a" and "is".

### 5. Stemming

Reduce words to their root forms.

Example

- Playing → Play
- Played → Play
- Running → Run

### 6. Word Indexing

Assign a unique integer to each word.

### 7. Sequence Generation

Convert words into numerical sequences.

### 8. Padding Sequences

Make all sequences equal in length.

### 9. Train-Test Splitting

Use the predefined IMDB training and testing datasets.

# Task 2 – Text Representation

## Objective

Convert text into numerical features.

### 1. Bag of Words (BoW)

Represents text using word frequencies.

### 2. TF-IDF

Measures the importance of words in a document relative to the dataset.

### 3. Word Embedding

Converts words into dense numerical vectors.

### Comparison

| Feature | BoW | TF-IDF | Word Embedding |
|---|---|---|---|
| Representation | Word counts | Word importance | Dense vectors |
| Word order | No | No | Can be preserved in sequences |
| Semantic relationships | Limited | Limited | Can be learned |
| Computation | Low | Low | Higher during training |

# Task 3 – LSTM Model Development

## Objective

Build and train an LSTM-based sentiment classification model.

## Model Architecture

```text
Input Text
    |
Embedding Layer
    |
LSTM Layer
    |
Dense Layer
    |
Sigmoid Output
```

## Model Requirements

- Build the LSTM model
- Compile the model
- Train using training data
- Validate model performance
- Generate predictions

## Model Configuration

- Optimizer: Adam
- Loss Function: Binary Crossentropy
- Embedding Dimension: 64
- LSTM Units: 64
- Epochs: 5
- Batch Size: 64
- Output Activation: Sigmoid

# Task 4 – Model Evaluation

## Objective

Evaluate the performance of the sentiment classification model.

## Evaluation Metrics

### 1. Accuracy

Measures the percentage of correctly classified reviews.

### 2. Precision

Measures how many predicted positive reviews are actually positive.

### 3. Recall

Measures how many actual positive reviews are correctly identified.

### 4. F1 Score

Combines precision and recall.

### 5. Confusion Matrix

Displays correct and incorrect predictions.

## Visualizations

- Training vs Validation Accuracy
- Training vs Validation Loss
- Confusion Matrix
- Actual vs Predicted Sentiment Comparison

# Task 5 – Performance Analysis

## 1. Impact of Sequence Length

Sequence length affects model performance and training time. Longer sequences provide more context but require additional computational resources.

## 2. Importance of the Embedding Layer

The embedding layer converts words into numerical vectors and learns useful relationships between words.

## 3. Effect of LSTM Memory Cells

LSTM memory cells retain relevant information across a sequence.

The main gates are

- Input Gate
- Forget Gate
- Output Gate

## 4. Overfitting and Possible Solutions

Overfitting occurs when a model performs well on training data and poorly on unseen data.

### Solutions

- Use Dropout
- Apply Early Stopping
- Reduce model complexity
- Increase training data

## 5. Limitations of the Model

- Requires computational resources
- May struggle with sarcasm
- Long reviews may lose information during truncation
- Supports only positive and negative sentiments
- Movie reviews may differ from customer product reviews

# Conclusion

This project demonstrates sentiment analysis using NLP and LSTM.

The project covers text preprocessing, numerical representation, model development, evaluation and performance analysis.

The LSTM model predicts positive and negative sentiments from movie reviews. Its performance can be measured using accuracy, precision, recall, F1 score and confusion matrix.