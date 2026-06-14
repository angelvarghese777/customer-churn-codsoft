# Customer Churn Prediction
A machine learning model for predicting customer churn using Logistic Regression and Random Forest, selecting the most accurate model based on performance.


## Overview
I did this project as part of the CodSoft internship tasks. This is a machine learning model that predicts whether a customer will stay subscribed to a service or leave.

Basically, we are trying to find out who might “churn” based on their past data.

To have more than one option, I trained and tested using Logistic Regression as well as Random Forest algorithms. Depending on prediction accuracy, the final output is selected, and the chosen algorithm is also shown.

---

## About the dataset
The dataset contains information about customers like:

- Credit Score  
- Geography  
- Gender  
- Age  
- Balance  
- Number of Products  
- Whether they are active or not  
- Estimated Salary  

**Target column:**

- `Exited` → 1 means customer left, 0 means customer stayed  

---

## Steps followed

### 1. Cleaned the data
Dropped columns like:

- RowNumber  
- CustomerId  
- Surname  

These don’t really help in prediction; they are just identifiers.

---

### 2. Converted text data into numbers
Machine learning models don’t understand text, so we used Label Encoding for:

- Gender  
- Geography  

Now everything is in numerical form.

---

### 3. Split the data
The dataset was split into:

- Training data (to train the model)  
- Test data (to check performance on unseen data)  

Used 80% for training and 20% for testing.

---

## Models used

### Logistic Regression
This was used as a starting (baseline) model.  
It basically tries to find a relationship between input features and the probability of a customer leaving.

I also used StandardScaler here because Logistic Regression works better when all features are on a similar scale. Very large values can affect performance.

---

### Random Forest
This is a more powerful model.  
It builds multiple decision trees and takes a majority vote as the final answer.

It usually works better on more complex datasets, so I used it for comparison.

---

## Results (for this specific dataset)

| Model                | Accuracy |
|---------------------|----------|
| Logistic Regression | ~81.55%  |
| Random Forest       | ~86.45%  |

---

## Final decision
After comparing both models, Random Forest performed better on this dataset.  
So I chose Random Forest as the final model for this project.

---

## Conclusion
This project helped me understand the basic machine learning workflow:

- Cleaning data  
- Encoding categorical values  
- Training models  
- Comparing results  
- Choosing the best model based on performance  

It also showed me that different models can give different results, and we choose the best one based on how they perform on test data.

---

## Note
I still don’t fully know the deep math behind these models, but I understand how they work at a basic level and how to use them in real problems like this.
