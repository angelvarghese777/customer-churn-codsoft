# Customer Churn Prediction

## Overview
I did this project as part of codsoft internship selection tasks.This is a machine learning model which prediicts if a customer will stay subscribed to a particular service.
Basically, we are trying to find out who might “churn” based on their past data.to have more than one option i trained and tested using logistic regression as well as random forest algorithms.
Depending upon prediction accuracy the final output will be selected and the algorithm selected will also will be shown.

---

## about the dataset
The dataset contains information about customers like:

- Credit Score  
- Geography  
- Gender  
- Age  
- Balance  
- Number of Products  
- Whether they are active or not  
- Estimated Salary  

Target column:
- `Exited` → 1 means customer left, 0 means customer stayed

---

## Steps followed

### 1. Cleaned the data
Dropped columns like:
- RowNumber  
- CustomerId  
- Surname  

because they don’t really help in prediction, they are just identifiers.

---

### 2. Converted text data into numbers
Machine learning models don’t understand text, so we should use Label Encoding for:

- Gender  
- Geography  

everything is now in numerical form.

---

### 3. Split the data
 split the dataset into:
- Training data (to teach the model)
- Test data (to check how well it performs on new data)

Used 80% for training and 20% for testing.

---

## Models used

### Logistic Regression
This was used as a starting model.  
It basically tries to find a relationship between input features and the probability of a customer leaving.

I also used StandardScaler here because Logistic Regression works better when all features are on a similar scale.very bigger number values might mess up performance.

---

### Random Forest
This is a more powerful model.  
It builds multiple decision trees and takes the majority vote as the final answer.

It usually works better on more complex datasets, so I used it for comparison.

---

## Results (for this specific dataset)

| Model | Accuracy |
|------|----------|
| Logistic Regression | ~81.55% |
| Random Forest | ~86.45% |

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
