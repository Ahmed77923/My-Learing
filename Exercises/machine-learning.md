# Machine Learning Exercises

Solutions: [`solutions/machine-learning-solutions.md`](./solutions/machine-learning-solutions.md).

## Beginner

1. Load `sklearn.datasets.load_wine()`, split it train/test, and train a `LogisticRegression` — report test accuracy.
2. Explain, in writing, why `random_state` should be fixed when comparing two models — then demonstrate it by running the same split twice with different random states and comparing the two accuracy numbers.
3. Build a confusion matrix for your wine classifier and identify which two classes (if any) get confused most.

## Intermediate

4. Reproduce `../Sourse/DataCampTask.py`'s `GridSearchCV` search over L1-regularized logistic regression's `C` parameter, but on the wine dataset instead of `heart.csv` — report the best `C` and the number of nonzero coefficients at that value.
5. Compare one-vs-rest vs. multinomial (softmax) logistic regression on the wine dataset (3 classes) — report both test accuracies and explain any difference you see.
6. Train an SVM with a linear kernel on the wine dataset, then retrain using ONLY the support vectors — confirm the decision boundary/accuracy is unchanged, exactly replicating `DataCampTask.py`'s demonstration.

## Advanced

7. Deliberately create a class-imbalanced version of a binary classification dataset (e.g. by dropping 90% of one class), train a classifier, and show how accuracy alone misrepresents performance — then report precision/recall/F1 per class to show the real picture.
8. Implement 5-fold cross-validation manually (without `GridSearchCV` or `cross_val_score`) to understand exactly what it's doing internally, then confirm your manual implementation's average score matches `cross_val_score`'s.
9. Pick a dataset, train both L1 and L2 regularized logistic regression at several `C` values, and plot how many coefficients go to exactly zero under L1 as `C` decreases — explain the resulting curve.
