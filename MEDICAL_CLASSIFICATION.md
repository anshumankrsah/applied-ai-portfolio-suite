# Explainable Medical Image Classification — PathMNIST

Public, AI-assisted **reference implementation** of the academic CNN / Grad-CAM project listed on my CV. This is a newly created reproducibility demo, not an archive of the original academic source or a trained checkpoint. No private research or patient data is included.

[Download complete reference source](medical-image-classification.zip).

## Workflow

PathMNIST (public MedMNIST benchmark) → train/validation/test split → CNN classifier → held-out accuracy and macro F1 → Grad-CAM heatmap → Gradio upload demo.

## Run locally

Python 3.10–3.12 is recommended. Create a virtual environment and install:

```sh
python -m pip install -r requirements.txt
python train.py --epochs 5 --checkpoint model.pt
python app.py --checkpoint model.pt
```

Training downloads the public PathMNIST dataset through MedMNIST. The script uses its official splits, selects the best checkpoint using validation accuracy only, and prints test accuracy and macro F1 at the end. The checkpoint must be generated locally: a random/untrained checkpoint is not acceptable for predictions. Open the printed localhost Gradio URL to upload an educational sample image. The label scores are model outputs, not diagnostic probabilities.

## Files

- `model.py`: compact CNN and gradient-weighted class activation map.
- `train.py`: reproducible training and held-out evaluation.
- `app.py`: local Gradio inference UI with original image, predicted tissue labels and an overlaid heatmap.
- `heatmap.py`: normalized and colorized heatmap helper.
- `test_heatmap.py`: deterministic image/heatmap tests; optional CNN shape and Grad-CAM tests when PyTorch is installed.

```sh
python -m unittest discover -v
```

## Validation and limitations

Heatmap unit tests were run locally. PyTorch/MedMNIST/Gradio were not installed in the authoring environment, so model training, accuracy and the interactive Gradio UI have not been executed there. No accuracy or clinical performance is claimed. This project is for learning only; do not upload patient-identifiable data or use its output for diagnosis. PathMNIST is a low-resolution benchmark, not a clinical validation dataset. Follow the MedMNIST dataset terms and citations if you use the dataset: https://medmnist.com/.

