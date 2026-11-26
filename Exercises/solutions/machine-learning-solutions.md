# Machine Learning Exercise Solutions

Corresponds to [`../machine-learning.md`](../machine-learning.md).

## Beginner

**1.**
```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

data = load_wine()
X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.2, random_state=0)
model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
print(model.score(X_test, y_test))
```

**2.** Run the split with `random_state=0` and `random_state=1`, print both `model.score(...)` values — they will typically differ by a small amount purely due to which rows landed in train vs. test, which is exactly why a fixed `random_state` is necessary to make two experiments actually comparable.

**3.**
```python
from sklearn.metrics import confusion_matrix
preds = model.predict(X_test)
print(confusion_matrix(y_test, preds))
```
Look for the largest off-diagonal values — that cell's row/column tell you which two classes are confused.

## Intermediate

**4.**
```python
from sklearn.model_selection import GridSearchCV

lr = LogisticRegression(solver="liblinear", penalty="l1")
searcher = GridSearchCV(lr, {"C": [0.001, 0.01, 0.1, 1, 10]})
searcher.fit(X_train, y_train)
print(searcher.best_params_)
print(searcher.best_estimator_.coef_)
```

**5.** Train with `multi_class="ovr"` and `multi_class="multinomial"` on the same split, compare `.score(X_test, y_test)` — on a well-separated dataset like wine, expect them to be close; any gap is worth explaining via each approach's independent-vs-joint decision boundary.

**6.**
```python
from sklearn.svm import SVC
svm = SVC(kernel="linear").fit(X_train, y_train)
X_small, y_small = X_train[svm.support_], y_train[svm.support_]
svm_small = SVC(kernel="linear").fit(X_small, y_small)
print(svm.score(X_test, y_test), svm_small.score(X_test, y_test))   # should be very close/identical
```

## Advanced

**7.** Build the imbalanced set (`X[y != 1]` plus a small random sample of `X[y == 1]`), train, then print `accuracy_score` alongside `classification_report` — the gap between a high accuracy and a near-zero recall on the minority class is the point of the exercise.

**8.** Manually split `X_train` into 5 folds (`np.array_split` on shuffled indices), loop training/validating on each, average the 5 scores, and confirm it's close to `cross_val_score(model, X_train, y_train, cv=5).mean()`.

**9.** Loop `C` over a log-spaced range, fit L1 logistic regression at each, and plot `np.count_nonzero(model.coef_)` vs. `C` — expect a step-function-like curve where nonzero coefficients increase as `C` increases (weaker regularization).
