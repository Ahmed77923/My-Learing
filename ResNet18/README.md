# ResNet18 — Built From Scratch, Fine-Tuned Three Ways, Deployed

This is your original ResNet18 project: `ResNet18.ipynb` builds the architecture from scratch (`BasicBlock`, residual connections, the full layer stack), `Fine-tuning.ipynb` compares feature-extraction vs. partial vs. full fine-tuning on the pretrained ImageNet weights, `train.py` is the real training script (early stopping, MLflow tracking, CIFAR-10), and `app.py` is a Streamlit app serving the trained checkpoint. `artifacts/`, `data/`, `outputs/`, and `mlflow.db` are this project's real training outputs — nothing here has been modified.

**Taught in depth at:** [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md).

**Used as a project in:** [`../Projects/01-cv-resnet18-cifar10.md`](../Projects/01-cv-resnet18-cifar10.md).

Run training:

```bash
python ResNet18/train.py
```

Run the app:

```bash
streamlit run ResNet18/app.py
```
