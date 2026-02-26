# E2E
# End-to-End Learning for High Energy Physics (E2E)

This repository contains multiple End-to-End (E2E) deep learning implementations 
for High Energy Physics (HEP) tasks developed under the Machine Learning for Science (ML4SCI) initiative.

The goal of these projects is to apply modern deep learning architectures 
such as Graph Neural Networks (GNNs), Transformers, and Autoencoders 
directly to detector-level data, eliminating the need for handcrafted physics features.

---

## 🔬 Scientific Motivation

In particle physics experiments (e.g., CMS at CERN), events generate complex detector outputs.

Traditional workflows rely heavily on:
- Feature engineering
- Domain-specific preprocessing
- Manual reconstruction pipelines

End-to-End learning enables models to:
- Learn directly from raw detector data
- Automatically extract meaningful representations
- Improve generalization and automation

This repository serves as a collection of experimental E2E implementations 
across different model families and tasks.

---

## 📂 Repository Structure

Each folder corresponds to an independent E2E implementation:

### Graph Neural Networks
- `E2E_GNN_CMS_Anthony_Song/`
- `GNN_for_E2E_Shravan_Chaudhari/`

These projects use particle-level graph representations and message-passing architectures 
to classify or regress event-level properties.

---

### Regression-Based Models
- `E2E_GNN_Regression_Jai_Bardhan/`
- `E2E_Regression_Anis_Ismail/`

Focused on predicting continuous physical quantities directly from detector data.

---

### Transformer-Based Architectures
- `E2E_Visual_Image_Transformer_Diptarko_Choudhury/`
- `E2E_Visual_Image_Transformer_Ka_Wa_Ho/`

Apply Vision Transformers to calorimeter image representations.

---

### Masked Autoencoders (MAE)
- `E2E_MAE_Lokesh_Badisa/`
- `Masked_AutoEncoders_E2E_GSCO24_Shashank_Shukla/`

Self-supervised learning approaches for representation learning in HEP.

---

### Self-Supervised Pretraining
- `E2E_IJEPA_Riccardo_Tripodi/`

Implements Joint-Embedding Predictive Architectures (JEPA) for physics data.

---

### Symmetry-Aware Networks
- `E2E_Symmetry_Aware_Nets_Diptarko_Choudhury/`

Explores physically-informed architectures that respect symmetry constraints.

---

## ⚙️ Installation

### 1. Clone the repository
git clone https://github.com/<your-username>/E2E-Aaditya.git
cd E2E-Aaditya

### 2. Create a virtual environment
python -m venv venv
source venv/bin/activate # Linux/Mac
venv\Scripts\activate # Windows

### 3. Install dependencies
pip install -r requirements.txt

---

## 📦 Dependencies

Typical dependencies include:

- Python 3.9+
- PyTorch
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Jupyter Notebook

(See `requirements.txt` for exact versions.)

---

## 🚀 Running Experiments

Each folder contains its own training scripts or notebooks.

Example:
cd E2E_GNN_CMS_Anthony_Song
python train.py

Or open notebooks:
jupyter notebook

Run cells sequentially to reproduce results.

---

## 📊 Experimental Goals

Across all projects, the primary goals are:

- Event classification
- Particle-level regression
- Self-supervised representation learning
- Performance comparison between model families

Evaluation metrics may include:
- Accuracy
- ROC-AUC
- Mean Squared Error (MSE)
- Loss convergence curves

---

## 🔁 Reproducibility

To ensure reproducibility:

- Fix random seeds
- Document dataset preprocessing steps
- Specify GPU/CPU environment
- Track hyperparameters used in experiments

Future improvements may include:
- Standardized dataset loaders
- Unified training pipeline
- Centralized evaluation scripts

---

## 🏗 Suggested Repository Improvements

To enhance maintainability and collaboration:

- Introduce a unified `src/` directory
- Standardize training scripts across folders
- Add shared utilities for dataset handling
- Implement experiment logging (e.g., TensorBoard or Weights & Biases)
- Add CI testing for reproducibility

---

## 🤝 Contribution Guidelines

Contributions are welcome in the following areas:

- Documentation improvements
- Code refactoring for modularity
- Bug fixes
- Performance optimization
- Reproducibility improvements

Please open an issue before submitting major changes.

---

## 📚 References

- Graph Neural Networks for Particle Physics
- Vision Transformers (Dosovitskiy et al.)
- Masked Autoencoders (He et al.)
- Joint Embedding Predictive Architectures (JEPA)
- ML4SCI Initiative

---

