# 3D Mesh Normalization and Quantization Pipeline

This project implements a complete mesh processing workflow across three tasks:

1. **Task 1:** Load and inspect a 3D mesh (.obj)  
2. **Task 2:** Normalize and quantize vertex data  
3. **Task 3:** Reconstruct, compute error metrics, and visualize results  

All functionality is modularized inside the `scripts/` package.  
The Jupyter notebook `exp1.ipynb` orchestrates all tasks end-to-end.

---

## 🧭 How to Run

### Prerequisites
- Python 3.10 +
- Install dependencies:
  ```bash
  pip install -r requirements.txt
