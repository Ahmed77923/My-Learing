# Sourse — PyTorch, CNN, and Scikit-learn Experiments

This folder holds your original early deep-learning and classical-ML work: `PyTorch.ipynb` (tensors, autograd, `nn.Module`, training loops), `CNN.ipynb` and `app.py` (a `SimpleCNN` trained on CIFAR-10 and served with Streamlit), `sklearn.ipynb`, `DataCampTask.py` (L1-regularized logistic regression, `GridSearchCV`, OVR vs. softmax, SVM support vectors), and `pandes.py` (probability distributions — binomial and uniform — applied to simple business scenarios). `data/`, `test_images/`, `best_simple_cnn.pth`, `mlruns/`, and `mlflow.db` are this project's real artifacts — nothing here has been modified.

(The folder name is spelled "Sourse" in the original repository and has been left as-is, per the rule not to rename existing folders.)

**Taught in depth at:**
- [`../Deep Learning/03-pytorch-fundamentals.md`](../Deep%20Learning/03-pytorch-fundamentals.md) and [`../Computer-Vision/01-image-fundamentals-and-cnns.md`](../Computer-Vision/01-image-fundamentals-and-cnns.md) — `PyTorch.ipynb`, `CNN.ipynb`, `app.py`
- [`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md) — `DataCampTask.py`
- [`../Mathematics-Statistics/05-distributions.md`](../Mathematics-Statistics/05-distributions.md) — `pandes.py`

Run the app:

```bash
streamlit run "Sourse/app.py"
```
