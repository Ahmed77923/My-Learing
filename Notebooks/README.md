# Notebooks — Index

This page specifically catalogs your **original-work notebooks** — the ones that existed before the learning system did, physically living in `Sourse/`, `ResNet18/`, `YOLO/`, `mlflow/`, `Deep Learning/Mathematics/` — with no files moved (per [`../00_Roadmap/README.md`](../00_Roadmap/README.md)'s rule against relocating your original work). Use this page to jump directly to any of those, and see which taught subject explains it.

**This is not the index of the ~95 new practical notebooks** added across every subject folder (`Python/python_fundamentals.ipynb`, `RAG/rag.ipynb`, `LLMs/transformer_block_from_scratch.ipynb`, and so on) — there is deliberately no centralized notebook folder for those. Each subject folder has its own `docs.md` with a "Practical Implementation" section linking every notebook that lives inside it; start there (e.g. [`../RAG/docs.md`](../RAG/docs.md), [`../Machine-Learning/docs.md`](../Machine-Learning/docs.md)) rather than expecting this page to list them.

Several of the original notebooks below were also faithfully **copied** (never moved) into their matching subject folder so that folder is self-contained — e.g. `ResNet18/ResNet18.ipynb` → `Computer-Vision/resnet.ipynb`, `mlflow/mlflow.ipynb` → `MLOps/mlflow_tracking_demo.ipynb`, `Sourse/PyTorch.ipynb` → `Deep Learning/pytorch_fundamentals.ipynb`. The copies are listed in that subject's `docs.md`, not here.

| Notebook | What it contains | Taught in depth at |
|---|---|---|
| [`../Deep Learning/Mathematics/info.ipynb`](../Deep%20Learning/Mathematics/info.ipynb) | A short scratch notebook (kurtosis on a DataFrame with an outlier; a chain rule note) | [`../Deep Learning/Mathematics/README.md`](../Deep%20Learning/Mathematics/README.md), [`../Data-Analysis/01-data-cleaning-and-eda.md`](../Data-Analysis/01-data-cleaning-and-eda.md) |
| [`../mlflow/mlflow.ipynb`](../mlflow/mlflow.ipynb) | A shorter, working MLflow demo: tracking URI, experiments, runs, params/metrics, artifacts, model logging, search_runs, model versions | [`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md) |
| [`../mlflow/mlflow_master_learning_notebook.ipynb`](../mlflow/mlflow_master_learning_notebook.ipynb) | Your own genuinely thorough 68-cell MLflow reference — Tracking through the Model Registry, aliases vs. deprecated Stages, a full end-to-end template, an API cheat sheet | [`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md) |
| [`../ResNet18/ResNet18.ipynb`](../ResNet18/ResNet18.ipynb) | ResNet18 built from scratch — `BasicBlock`, the full architecture, a tensor-shape table | [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md) |
| [`../ResNet18/Fine-tuning.ipynb`](../ResNet18/Fine-tuning.ipynb) | Three fine-tuning strategies compared: feature extraction (head), partial, full | [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md) |
| [`../Sourse/CNN.ipynb`](../Sourse/CNN.ipynb) | `SimpleCNN`, pooling experiments, CIFAR-10 training/checkpoint loading | [`../Computer-Vision/01-image-fundamentals-and-cnns.md`](../Computer-Vision/01-image-fundamentals-and-cnns.md) |
| [`../Sourse/PyTorch.ipynb`](../Sourse/PyTorch.ipynb) | Tensors, autograd, `nn.Linear`, a feedforward network, training loop, `Dataset` | [`../Deep Learning/03-pytorch-fundamentals.md`](../Deep%20Learning/03-pytorch-fundamentals.md) |
| [`../Sourse/sklearn.ipynb`](../Sourse/sklearn.ipynb) | A started/sparse scikit-learn notebook | [`../Machine-Learning/README.md`](../Machine-Learning/README.md) — a good candidate to fill in further as practice |
| [`../YOLO/note.ipynb`](../YOLO/note.ipynb) | IoU and NMS implemented from scratch | [`../Computer-Vision/02-object-detection-fundamentals.md`](../Computer-Vision/02-object-detection-fundamentals.md) |
| [`../YOLO/treain_YOLO.ipynb`](../YOLO/treain_YOLO.ipynb) | YOLO training/inference experiments, `kagglehub` dataset loading | [`../Computer-Vision/04-yolo-and-realtime-detection.md`](../Computer-Vision/04-yolo-and-realtime-detection.md) |
| [`../YOLO/yolo-webcam/anaysis/note.ipynb`](../YOLO/yolo-webcam/anaysis/note.ipynb) | EDA over the webcam detection logs — class analysis, thresholds, started FPS/confidence analysis | [`../Computer-Vision/04-yolo-and-realtime-detection.md`](../Computer-Vision/04-yolo-and-realtime-detection.md), [`../Data-Analysis/02-feature-engineering-and-visualization.md`](../Data-Analysis/02-feature-engineering-and-visualization.md) |

## Notebooks worth finishing

One notebook above is visibly incomplete, and is a good, low-friction practice target rather than starting from a blank file:

- **`YOLO/yolo-webcam/anaysis/note.ipynb`** — has `class_analysis` started and some threshold/plotting scaffolding, but the FPS-over-time and confidence-distribution analysis aren't finished. [Computer-Vision Exercise 9](../Exercises/computer-vision.md) is built specifically around completing this.

`Sourse/sklearn.ipynb` is no longer on this list: the original (mostly empty section markers) is untouched as always, but a finished, expanded copy — SGD/polynomial/Lasso/Ridge/ElasticNet regression, logistic/softmax regression, decision trees, a classification bridge, Random Forest, SVM, and a model comparison — now lives at [`../Machine-Learning/sklearn_practice.ipynb`](../Machine-Learning/sklearn_practice.ipynb), linked from [`../Machine-Learning/docs.md`](../Machine-Learning/docs.md).
