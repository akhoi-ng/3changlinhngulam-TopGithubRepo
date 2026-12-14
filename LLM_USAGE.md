# LLM Usage Log

Following Section 6 of the project requirements, this file records every significant use of LLM tools (ChatGPT, Claude, Copilot, ...) during the project.

| # | Date | Member | Tool | What we asked | How we used or changed the answer |
|---|---|---|---|---|---|
| 1 | 2026-11-27 | Nguyễn Anh Khôi | Claude (Claude Code) | Set up the overall project skeleton: folder layout (`data/`, `src/`, `notebooks/`), README template, `environment.yml`, and the three notebook outlines. | Kept the structure. The team filled in the dataset details, member list and question assignments by hand. All analysis content is still to be written by the team. |
| 2 | 2026-12-03 | Nguyễn Anh Khôi | Claude (Claude Code) | Explain the outputs and technical terms in Section 2 (data exploration) of notebook 01, and review the wording of our observations. | We wrote the observations and decisions in our own words. Claude explained the terms we were unsure about and corrected wording or numbers that changed the meaning, keeping our writing style. |
| 3 | 2026-12-10 | Ngô Trần Anh Khoa | OpenAI Codex | Help set up the environment, propose Q5/Q6, generate and run both analyses in English, and integrate their findings. | Used Codex as a supporting tool for troubleshooting, Matplotlib installation, code suggestions, plot generation, and documentation improvements. |
| 4 | 2026-12-14 | Nguyễn Tấn Hiệu | Claude (Claude Code) | Review the Q3 and Q4 notebooks against the project requirements, check every number in the results text against the outputs, and fill the missing Q3/Q4 parts (question formulation in notebook 01, README, summary). | Claude found a missing data file (`language_meta.csv`) and a few sentences that did not match the outputs (Q3: the "100×" claim, the `openai` change without 2023, an unshown `pytorch` number; Q4: Kotlin left out).
