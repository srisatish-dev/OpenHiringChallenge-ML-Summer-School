# Day 2: Environment Setup & Verification

## Tools Verified
| Tool | Version / Status | Verification Command |
| :--- | :--- | :--- |
| Python | 3.13.7 | `python --version` |
| Git | 2.53.0.windows.1 | `git --version` |
| JupyterLab | 4.4.10 | `python -m jupyter --version` |
| Notebook | 7.4.7 | `python -m jupyter --version` |
| IPython / ipykernel | 9.7.0 / 7.1.0 | `python -m jupyter --version` |
| VS Code | 1.151.1 | `code --version` |

## Verification Steps
1. Executed `python Week-1/Day-2/verify_environment.py` to programmatically confirm Python, Git, and Jupyter package availability.
2. Verified `welcome_notebook.ipynb` executes cleanly using `python -m jupyter nbconvert --to notebook --execute --inplace Week-1/Day-2/welcome_notebook.ipynb`.
3. Confirmed Git remote tracking to `origin/main`.
