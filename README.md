# Top GitHub Repositories – CSC17104 Final Project

> CSC17104 – Programming for Data Science, Faculty of Information Technology, University of Science (VNU-HCM).

## Team members

| Student ID | Full name | Questions owned |
|---|---|---|
| 24127430 | Nguyễn Anh Khôi | Q1, Q2 |
| 24127373 | Nguyễn Tấn Hiệu | Q3, Q4 |
| 24127061 | Ngô Trần Anh Khoa | Q5, Q6 |

## Task breakdown

| Task | Owner(s) |
|---|---|
| Data collection | Nguyễn Anh Khôi |
| Data exploration and preprocessing (`01_collection_exploration.ipynb`, sections 1–2) | Nguyễn Anh Khôi |
| Question formulation (`01_collection_exploration.ipynb`, section 3) | each owner writes their own two questions |
| Analysis Q1–Q6 | see question list below |
| README, slides | _TBD_ |

## Dataset

- **Name:** Most Popular Github Repositories (Projects)
- **Source:** Kaggle – <https://www.kaggle.com/datasets/donbarbos/github-repos> (version 4)
- **Author / organization:** Canard ([donbarbos](https://www.kaggle.com/donbarbos) on Kaggle)
- **Publication date:** first published 2023-09-24, last updated 2023-10-01
- **License:** [CC0: Public Domain](https://creativecommons.org/publicdomain/zero/1.0/). The author also notes that the GitHub API Terms of Service apply: the data may not be used for spamming, including selling GitHub users' personal information (e.g. to recruiters, headhunters or job boards).
- **Collection method:** collected by the author with the GitHub Search API. Because the API returns at most 1,000 results per query, the author looped over star ranges (`stars:{low}..{high}`) small enough that each query returned fewer than 1,000 repositories. Only repositories with more than 167 stars are included, and the values are a snapshot taken around September 2023.
- **Size:** 215,029 rows × 24 columns, in a single file `repositories.csv` (zip archive: 23.29 MB)
- **Columns:** `Name`, `Description`, `URL`, `Created At`, `Updated At`, `Homepage`, `Size`, `Stars`, `Forks`, `Issues`, `Watchers`, `Language`, `License`, `Topics`, `Has Issues`, `Has Projects`, `Has Downloads`, `Has Wiki`, `Has Pages`, `Has Discussions`, `Is Fork`, `Is Archived`, `Is Template`, `Default Branch`

### Related public notebooks

| Notebook | Author | How our questions differ |
|---|---|---|
| _TBD_ | _TBD_ | _TBD_ |

## Questions

Questions are numbered by owner (Q1–Q2, Q3–Q4, Q5–Q6), so the numbers stay the same if a question's content or type changes. Depth criteria (D1–D6) apply to non-ML questions only.

| # | Question | Owner | Type | Depth criteria | Notebook |
|---|---|---|---|---|---|
| Q1 | _TBD_ | Nguyễn Anh Khôi | Non-ML | _TBD_ | `02_analysis_q1.ipynb` |
| Q2 | _TBD_ | Nguyễn Anh Khôi | ML | – | `03_ml_q2.ipynb` |
| Q3 | _TBD_ | Nguyễn Tấn Hiệu | _TBD_ | _TBD_ | `02_analysis_q3.ipynb` |
| Q4 | _TBD_ | Nguyễn Tấn Hiệu | _TBD_ | _TBD_ | `02_analysis_q4.ipynb` |
| Q5 | _TBD_ | Ngô Trần Anh Khoa | _TBD_ | _TBD_ | `02_analysis_q5.ipynb` |
| Q6 | _TBD_ | Ngô Trần Anh Khoa | _TBD_ | _TBD_ | `02_analysis_q6.ipynb` |

## Key findings

_TBD_

## Repository structure

```
.
├── README.md
├── environment.yml
├── LLM_USAGE.md
├── data/
│   ├── raw/          # original data downloaded from Kaggle (not committed)
│   └── processed/    # cleaned data produced by the notebooks (not committed)
├── src/
│   └── data.py       # shared paths, load_clean(), report_rows()
├── notebooks/
│   ├── 01_collection_exploration.ipynb   # data collection, exploration, preprocessing, questions
│   ├── 02_analysis_q1.ipynb              # one notebook per question (Q3–Q6: type to be decided)
│   ├── 02_analysis_q3.ipynb
│   ├── 02_analysis_q4.ipynb
│   ├── 02_analysis_q5.ipynb
│   ├── 02_analysis_q6.ipynb
│   ├── 03_ml_q2.ipynb                    # ML question
│   └── 04_summary.ipynb                  # key findings, limitations, future work, reflections
└── slides.pdf
```

Each question has its own notebook so that members can work on separate branches without merge conflicts. A question notebook that switches between non-ML and ML is renamed with the matching prefix (`02_analysis_` or `03_ml_`).

Code used by more than one notebook lives in `src/`. The question notebooks import it with:

```python
import sys
from pathlib import Path
sys.path.append(str(Path.cwd().parent))
from src.data import load_clean, report_rows
```

## How to run

1. **Create the environment**

   ```bash
   conda env create -f environment.yml
   conda activate topgithub
   ```

   If the environment was created before `libblas=*=*openblas` was added to `environment.yml`, switch it to OpenBLAS once (the MKL build crashes the Jupyter kernel on Windows when plotting or fitting models):

   ```bash
   conda install -n topgithub -c conda-forge "libblas=*=*openblas"
   ```

2. **Download the data** into `data/raw/`

   With the Kaggle CLI (requires a Kaggle API token in `~/.kaggle/kaggle.json`):

   ```bash
   kaggle datasets download -d donbarbos/github-repos -p data/raw --unzip
   ```

   Or download it manually from the Kaggle page and extract it into `data/raw/`.

3. **Run the notebooks in order**

   1. `notebooks/01_collection_exploration.ipynb` – **run this first.** It saves the cleaned data to `data/processed/repositories_clean.pkl`, which every other notebook reads through `load_clean()`. The file is not committed, so each member runs notebook 01 once on their own machine.
   2. The question notebooks `02_analysis_q*.ipynb` and `03_ml_q2.ipynb`, in any order.
   3. `notebooks/04_summary.ipynb`
