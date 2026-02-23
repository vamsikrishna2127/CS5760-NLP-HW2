CS5760 – Natural Language Processing
Homework 2

Student Name: Vamsi Krishna Pamulapati
Student ID: 700792520
Semester: Spring 2026
University: University of Central Missouri

Assignment Overview

This homework covers both theoretical and programming components of:

Naive Bayes Document Classification

Harms in Classification Systems

Bigram Language Models

Zero-Probability Problem & Laplace Smoothing

Backoff Language Models

Evaluation Metrics (Precision, Recall, Macro & Micro Averaging)

📖 Part I – Writing Calculations

This section includes step-by-step calculations for:

1️⃣ Document Classification

Computed probability of document: “predictable no fun”

Used Naive Bayes formula

Compared positive and negative class scores

Assigned class based on higher probability

2️⃣ Harms of Classification

Defined representational harm

Explained bias in sentiment systems

Discussed risks of toxicity classification

Explained dialect performance issues

3️⃣ Bigram Probabilities

Computed sentence probabilities using MLE

Compared two sentences

Demonstrated zero-probability problem

Applied Laplace smoothing

4️⃣ Backoff Model

Computed trigram probability

Used bigram backoff when trigram was unseen

Explained why backoff is necessary

5️⃣ Evaluation Metrics

Calculated precision and recall per class

Computed macro-averaged metrics

Computed micro-averaged metrics

Explained difference between macro and micro averaging

💻 Part II – Programming
Bigram Language Model Implementation
Training Corpus
<s> I love NLP </s>
<s> I love deep learning </s>
<s> deep learning is fun </s>
Program Features

