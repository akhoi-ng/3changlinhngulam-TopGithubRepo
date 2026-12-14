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
| README | Nguyễn Anh Khôi (each owner wrote the parts about their own questions) |
| Slides | Ngô Trần Anh Khoa |

## Dataset

- **Name:** Most Popular Github Repositories (Projects)
- **Source:** Kaggle – <https://www.kaggle.com/datasets/donbarbos/github-repos> (version 4)
- **Author / organization:** Canard ([donbarbos](https://www.kaggle.com/donbarbos) on Kaggle)
- **Publication date:** first published 2023-09-24, last updated 2023-10-01
- **License:** [CC0: Public Domain](https://creativecommons.org/publicdomain/zero/1.0/). The author also notes that the GitHub API Terms of Service apply: the data may not be used for spamming, including selling GitHub users' personal information (e.g. to recruiters, headhunters or job boards).
- **Collection method:** collected by the author with the GitHub Search API. Because the API returns at most 1,000 results per query, the author looped over star ranges (`stars:{low}..{high}`) small enough that each query returned fewer than 1,000 repositories. Only repositories with at least 167 stars are included (the author writes "more than 167", but the smallest value in the data is 167), and the values are a snapshot taken around September 2023.
- **Size:** 215,029 rows × 24 columns, in a single file `repositories.csv` (zip archive: 23.29 MB)
- **Columns:** `Name`, `Description`, `URL`, `Created At`, `Updated At`, `Homepage`, `Size`, `Stars`, `Forks`, `Issues`, `Watchers`, `Language`, `License`, `Topics`, `Has Issues`, `Has Projects`, `Has Downloads`, `Has Wiki`, `Has Pages`, `Has Discussions`, `Is Fork`, `Is Archived`, `Is Template`, `Default Branch`
- **Second table (Q4):** `data/external/language_meta.csv`, built by hand for the 16 general-purpose languages in the cleaned top-20 list: the year each language first appeared and its typing discipline, from the "First appeared" and "Typing discipline" fields of its English Wikipedia page (linked in the `Source` column). It is small, so it is committed.

### Related public notebooks

Public notebooks and analyses that use the same dataset (checked on 2026-12-09). Four are Kaggle notebooks attached to the dataset; the other four are on GitHub or a blog.

| Notebook | Author | What it covers | How our questions differ |
|---|---|---|---|
| [Github repos popularity AutoViz+CatBoost+SHAP](https://www.kaggle.com/code/dima806/github-repos-popularity-autoviz-catboost-shap) (Kaggle) | dima806 | Automated EDA (AutoViz, dataprep). CatBoost regression of `log10(Stars)` from created year, size, language, license, topics (bag of words), the `Has *` / `Is *` flags and default branch; RMSE against a mean baseline; SHAP explanations of each feature | Our Q2 (ML) predicts whether a repository reaches the top 10% of stars among repositories created in the same year (classification, PR-AUC) instead of `log10(Stars)` (regression, RMSE). It uses only information available when a repository is published and excludes `Size`, `Topics`, `Is Archived`, `Default Branch` and the `Has *` flags. It splits by time (train 2008-2019, test 2020-2022) instead of a random 50/50 split (stratified by creation year), and tunes with time-ordered cross-validation. |
| [Top_20_highest_ Forks_github_data_analysis](https://www.kaggle.com/code/sanjoymondal0/top-20-highest-forks-github-data-analysis) (Kaggle) | Sanjoy Mondal | Bar chart of the 20 repositories with the most forks | Our Q5 examines the median number of forks per 100 stars across programming languages. It accounts for differences in repository popularity by comparing repositories within four shared star ranges. |
| [notebook80bd4e0f1d](https://www.kaggle.com/code/ankitavakil/notebook80bd4e0f1d) (Kaggle) | Ankita Vakil | Top 10 languages by number of repositories; average stars per language | Our Q5 investigates how fork activity relative to stars varies across the five most common programming languages. We use a derived metric and compare language medians within common star ranges. Our Q4 does not compare average stars per language directly: it groups languages by the year they first appeared (from a second table), compares repositories created in the same year, because repositories in newer languages are younger, and adds bootstrap intervals. |
| [Github Repos Embedding](https://www.kaggle.com/code/eliasneuman/github-repos-embedding) (Kaggle) | Elias Neuman | Not an analysis: embeds `Name` + `Description` with OpenAI `text-embedding-ada-002` into LanceDB for semantic search | Not related: none of our questions use text embeddings or semantic search. Our Q2 only uses the description through whether a repo has one and its number of words. |
| [lmkq/Programming-for-Data-Science](https://github.com/lmkq/Programming-for-Data-Science) (GitHub) | Nguyễn Duy Đăng Khoa, Lê Mỹ Khánh Quỳnh (HCMUS, Programming for Data Science, 2024) | Which topics are most common; how topics relate to popularity; whether repository age affects stars/forks; whether having a homepage makes a repository more popular | Their age and homepage questions compare all repos without controlling for anything (correlation of age with stars and forks, ANOVA of stars and forks with vs without a homepage). Our Q2 doesn't measure the effect of age, it removes it: the target is the top 10% by stars among repos created in the same year. `Has Homepage` is one of several publishing features in a model trained on repos from 2008-2019 and tested on 2020-2022, and we check how much the result rests on it by retraining without it (PR-AUC 0.165 drops to 0.150). We also note that a homepage might be added after a repo becomes popular. Their topic questions rank topics by overall frequency and link them to stars. Our Q3 instead follows each topic's share of newly created tagged repos over time (2017–2019 against 2021–2023), with confidence intervals, a multiple-testing correction and three robustness versions. |
| [CupakabraNo1/repo-analysis](https://github.com/CupakabraNo1/repo-analysis) (GitHub, R) | CupakabraNo1 | Pearson/Spearman correlations between stars and maintenance variables, size and language popularity; K-means clustering (k = 4) on popularity, size and inactivity | Our Q6 examines the relationship between license-record availability and archive status. We use the explicit `Is Archived` flag and compare archive rates within creation cohorts, including a robustness check using three-year cohorts. |
| [bruno-santos382/dashboard-mineracao-dados](https://github.com/bruno-santos382/dashboard-mineracao-dados) (GitHub) | bruno-santos382 | Plotly dashboard: repositories created per year, whether older repositories have more stars, top 10 languages, license share, stars by language, star distribution, stars vs forks | Our Q5 combines language, stars and forks to compare median forks per 100 stars within shared star ranges. Our Q6 extends the analysis of license information by examining differences in archive rates between repositories with recorded and missing license information across creation cohorts. Their "stars by language" and "older repositories have more stars" are separate views; our Q4 puts them together and compares stars by language age within the same creation year. |
| [探索GitHub社区-热门项目及其特征分析](https://miyi23.top/shu-fen-github-cang-ku-tan-suo-fen-xi.html) (blog) | Bevis23 | Descriptive analysis: distributions of stars, forks and watchers; languages; license types; issues; use of project-management features; repository categories | Our Q1 goes beyond describing how often features are used: it compares open issues per 100 stars between repositories with and without Discussions inside the same star range and creation period, with bootstrap intervals and robustness checks. Our Q5 and Q6 investigate relationships between repository characteristics through derived metrics and subgroup comparisons. Q5 examines relative fork activity across languages, while Q6 evaluates whether archive-rate differences by license availability persist across creation cohorts. |

## Questions

Questions are numbered by owner (Q1–Q2, Q3–Q4, Q5–Q6), so the numbers stay the same if a question's content or type changes. Depth criteria (D1–D6) apply to non-ML questions only.

| # | Question | Owner | Type | Depth criteria | Notebook |
|---|---|---|---|---|---|
| Q1 | Among repositories with the Issues tab on, do repositories with GitHub Discussions turned on have fewer open issues per 100 stars than repositories in the same star range and creation period without it? How certain is the gap, and does it hold under other reasonable analysis choices? | Nguyễn Anh Khôi | Non-ML | D3, D4, D5, D6 | `02_analysis_q1.ipynb` |
| Q2 | Using only the information a developer has when publishing a repository (language, license, description, name, homepage, creation date), can we predict whether it ends up in the top 10% by stars among repositories created in the same year? Do the patterns learned from repositories created in 2008-2019 still hold for 2020-2022? | Nguyễn Anh Khôi | ML | - | `03_ml_q2.ipynb` |
| Q3 | Among repositories with at least 167 stars, which topics gained or lost the most share of newly created repositories between 2017–2019 and 2021–2023, and does the ranking of risers and fallers stay the same when we change the denominator, raise the star threshold for every creation year, or drop the incomplete year 2023? | Nguyễn Tấn Hiệu | Non-ML | D2, D3, D5, D6 | `02_analysis_q3.ipynb` |
| Q4 | Among popular repositories, do repositories written in languages that first appeared in 2009 or later (Go, Kotlin, Dart, TypeScript, Swift, Rust) have more stars than repositories in older languages created in the same year, and how large is the difference once the repository's own age is taken into account? | Nguyễn Tấn Hiệu | Non-ML | D1, D3, D4, D5 | `02_analysis_q4.ipynb` |
| Q5 | Among the five most common named languages, how large is the gap in median forks per 100 stars between Java and TypeScript, and does the language ranking hold across four and ten shared star ranges? | Ngô Trần Anh Khoa | Non-ML | D3, D4, D5, D6 | `02_analysis_q5.ipynb` |
| Q6 | How does the archived share differ by license-record status across creation years and three-year cohorts, and how sensitive are the gaps to excluding unrecognized licenses? | Ngô Trần Anh Khoa | Non-ML | D2, D3, D4, D5, D6 | `02_analysis_q6.ipynb` |

## Key findings

- **Q1.** Repositories with Discussions turned on have more open issues per 100 stars, not fewer. Compared with repositories in the same star range and creation period, the gap is +1.80 open issues per 100 stars (95% bootstrap interval 1.70-1.89). It is positive in all 20 cells and in all four robustness checks. The effect is moderate: for a random pair of similar repositories, the one with Discussions has more open issues per 100 stars 62% of the time. The snapshot can't tell whether Discussions was turned on because a project was already busy.
- **Q2.** Publishing information predicts a top-10% repository only weakly. On repositories created in 2020-2022, the gradient boosting model reached a PR-AUC of 0.165 (95% bootstrap interval 0.158-0.173) against 0.100 for random ranking, and 21% of the 10% highest-scored repositories really were top 10%. `Has Homepage` mattered most: 14.6% of repositories with a homepage were top 10%, against 7.6% without. The patterns learned from 2008-2019 still held for newer repositories, but less well (PR-AUC 0.165 on the test set against 0.189 in cross-validation).
- **Q3.** Popular new repositories moved towards generative AI, Rust and TypeScript, and away from TensorFlow and native mobile. Between 2017–2019 and 2021–2023, 112 of the 337 frequent topics changed share significantly (Bonferroni-corrected p < 0.05). `chatgpt` rose the most (0.04% to 3.76% of new tagged repos, +3.7 percentage points), followed by `rust` (+2.5 pp) and `typescript` (+2.5 pp); `tensorflow` fell the most (2.39% to 0.51%) while `pytorch` grew (3.21% to 4.05%). The ranking stays almost the same under three robustness versions (Spearman ≥ 0.93), but without 2023 the AI topics shrink a lot, so the AI wave is a 2023 phenomenon.
- **Q4.** Repos in newer languages (first appeared in 2009 or later) have about 22% more stars than older-language repos created in the same year: +0.085 in log10(stars), 95% bootstrap interval +0.079 to +0.090, against a naive +0.056 that is hidden by newer-language repos being younger. The gap is significant in every year from 2010 to 2022 but small (probability of superiority 0.52–0.67) and shrinks over time. It comes mostly from TypeScript, Go, Rust and Swift, and is not explained by static typing (older static vs older dynamic languages: +0.005).
- **Q5.** Java led TypeScript by 13.63 median forks per 100 stars (95% bootstrap interval 13.15 to 14.06). Java ranked first and TypeScript last in every quartile and decile. All five ranks matched the pooled order in 4 of 4 quartiles and 9 of 10 deciles.
- **Q6.** The archived share was 6.95% with a license record and 5.46% with missing information, a gap of +1.49 percentage points (95% bootstrap interval +1.26 to +1.72). Excluding unrecognized licenses reduced the gap to +1.27 points (+1.04 to +1.50). Both definitions gave positive gaps in 10 of 16 years and 4 of 6 three-year periods, but the signs changed in 2011 and 2022.

## Repository structure

```
.
├── README.md
├── environment.yml
├── LLM_USAGE.md
├── data/
│   ├── raw/          # original data downloaded from Kaggle (not committed)
│   ├── processed/    # cleaned data produced by the notebooks (not committed)
│   └── external/     # language_meta.csv: second table for Q4, built by hand (committed)
├── src/
│   └── data.py       # shared paths, load_clean(), report_rows()
├── notebooks/
│   ├── 01_collection_exploration.ipynb   # data collection, exploration, preprocessing, questions
│   ├── 02_analysis_q1.ipynb              # one notebook per question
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
