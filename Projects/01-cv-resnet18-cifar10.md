# Project 1: ResNet18 Transfer Learning on CIFAR-10

**Status: built on your own real code** — [`../ResNet18/train.py`](../ResNet18/train.py), [`../ResNet18/Fine-tuning.ipynb`](../ResNet18/Fine-tuning.ipynb), [`../ResNet18/app.py`](../ResNet18/app.py).

## Problem Statement

Classify CIFAR-10 images (10 classes, 32×32 RGB) using transfer learning from an ImageNet-pretrained ResNet18, track every run with MLflow, and serve the trained model through an interactive UI.

## Architecture

```text
CIFAR-10 dataset → DataLoader (train/val/test split) → ResNet18 (pretrained backbone, frozen) +
new fc head → training loop with early stopping → MLflow (params, metrics, checkpoint, model) →
Streamlit app loading the best checkpoint → user-uploaded image → top-5 prediction
```

## Tools

PyTorch, torchvision, MLflow, Streamlit, scikit-learn (for `classification_report`/`confusion_matrix`).

## Implementation Steps

1. Read [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md) in full before touching code — understand residual connections and the three fine-tuning strategies first.
2. Run `../ResNet18/train.py` as-is, and watch the MLflow UI (`mlflow server --backend-store-uri sqlite:///ResNet18/mlflow.db`) while it trains — confirm you can see params, the per-epoch metric curve, and the final artifacts.
3. Open `../ResNet18/Fine-tuning.ipynb` and run all three strategies (feature extraction, partial, full) on a small number of epochs each — record each one's trainable parameter count and final validation accuracy.
4. Modify `train.py` to try **partial fine-tuning** instead of feature extraction (unfreeze `layer4` in addition to `fc`) — rerun, and log it as a separate MLflow run with a descriptive `run_name`.
5. Compare the two runs in the MLflow UI: training time, final accuracy, and the confusion matrix artifact for each.
6. Run `../ResNet18/app.py` against whichever checkpoint performed best, and test it on a few real images from `../ResNet18/data` or your own.

## Code

The real implementation is `../ResNet18/train.py` and `../ResNet18/app.py` — don't re-write these; read and run them. Your own code for this project is the modification in step 4 (unfreezing `layer4`) and any instrumentation you add to compare runs.

## Testing

```text
- Verify train/val/test accuracy are each computed on the CORRECT split (no leakage)
- Verify the checkpoint saved is the BEST validation-loss epoch, not simply the last epoch
- Verify app.py's preprocessing (resize, normalization) matches train.py's EXACTLY —
  a mismatch here silently produces wrong predictions with no error at all
```

## Common Errors

- Forgetting `model.eval()` before inference in a modified script — leaves dropout/batchnorm in training mode, producing inconsistent predictions.
- Mismatched image normalization constants between training and the Streamlit app — always derive both from the same constants, not copy-pasted separately.
- Comparing fine-tuning strategies' results after different numbers of epochs — hold epoch count (or use consistent early-stopping patience) constant for a fair comparison.

## Improvements to Try

- Add data augmentation beyond what `train.py` already does, and measure the effect on validation accuracy.
- Log the confusion matrix for each class fine-tuning strategy and compare *which specific classes* each strategy struggles with.
- Wrap the trained model in a FastAPI endpoint per [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md), alongside the existing Streamlit app.

## What I Learned / What I'd Improve

> Fill this in after completing the project — specifically: which fine-tuning strategy actually won for CIFAR-10, and did that match what [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md) predicted it would, given CIFAR-10's dataset size relative to ImageNet?
