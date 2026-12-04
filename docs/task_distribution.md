# Task Distribution — Phase 1

**SW485-Project-Group3**

## Phase 1 Roles

| # | Member | Role |
|---|--------|------|
| 1 | Deema Alhudaithi | Coordinator + Problem Definition |
| 2 | Lina Almarouti | EDA + Results Visualization |
| 3 | Dana Aldhalaan | Preprocessing + Data Pipeline |
| 4 | Nouf Alotaibi | Logistic Regression |
| 5 | Dalia Almawash | Random Forest |
| 6 | Lamia Alromi | XGBoost |

## Responsibilities

### Member 1 — Coordinator + Problem Definition (Deema Alhudaithi)
- Set up the GitHub repository structure and README.
- Write the Problem Statement and Dataset Selection & Justification.
- Review and unify the notebook formatting and writing style.
- Build the model comparison notebook (`Phase1_Supervised_Learning.ipynb`) and compile the final Conclusion after team agreement.


### Member 2 — EDA + Results Visualization (Lina Almarouti)
- Full EDA: feature distributions, correlations, class distribution, and relationships with the target.
- Write an interpretation for every plot.
- During modeling: support model comparison visualizations (ROC curves, Accuracy / Precision / Recall / F1 comparison).

### Member 3 — Preprocessing + Data Pipeline (Dana Aldhalaan)
- Clean the data and document every step with its justification (missing values, encoding, scaling, feature selection, train/test split).
- Produce `preprocessed_data.csv`.
- Set up cross-validation and ensure all models use the same data and splits for a fair comparison.

### Member 4 — Logistic Regression (Nouf Alotaibi)
- Select and justify the model.
- Train, tune hyperparameters, and evaluate.
- Confusion matrix, ROC-AUC, and error analysis.

### Member 5 — Random Forest (Dalia Almawash)
- Select and justify the model.
- Train, tune hyperparameters, and evaluate.
- Confusion matrix, ROC-AUC, and error analysis.
- Feature Importance analysis.

### Member 6 — XGBoost (Lamia Alromi)
- Select and justify the model.
- Train, tune hyperparameters, and evaluate.
- Confusion matrix, ROC-AUC, and error analysis.
- Compare its performance with the other models.

## Shared Task

**Comparative Analysis & Final Model Selection**
All six members: Deema, Lina, Dana, Nouf, Dalia, and Lamia.

---

# Task Distribution — Phase 2

## Phase 2 Roles

| # | Member | Role |
|---|--------|------|
| 1 | Deema Alhudaithi | Unsupervised Learning: K-Means, Data Preparation and Integration Strategy |
| 2 | Dalia Almawash | Unsupervised Learning: GMM, Evaluation and Cluster Profiles |
| 3 | Nouf Alotaibi | Generative AI: Prompt Template 1 |
| 4 | Dana Aldhalaan | Generative AI: Prompt Template 2 |
| 5 | Lina Almarouti | Integration + Deployment |
| 6 | Lamia Alromi | Interactive Dashboard + Visual Analytics |

## Responsibilities

### Member 1 — Unsupervised Learning (Deema Alhudaithi)
- Data preparation for clustering: remove the target column and scale the features.
- Select and justify K-Means, choose the number of clusters, and implement it.
- Write the Integration Strategy section (how the clusters enhance the system).
- Provide the shared files for the team: `cluster_interface.py`, `cluster_model.joblib`, and `cluster_profiles.json`.

### Member 2 — Unsupervised Learning (Dalia Almawash)
- Select and justify the Gaussian Mixture Model (GMM), choose its number of components, and implement it.
- Evaluate and compare both algorithms (Silhouette, Davies-Bouldin, WCSS, BCubed) with PCA/t-SNE visualizations.
- Profile each cluster and describe what the groups mean for the advice system.

### Member 3 — Generative AI: Template 1 (Nouf Alotaibi)
- Design and document Prompt Template 1 (Individual Patient Risk Briefing).
- Test it with at least three cases (high, moderate and low risk) and save the outputs.
- Model setup and safe API-key handling
- Best prompt selection, integration plan, and ethical considerations and limitations in `Phase2_Generative_AI.ipynb` (shared with Dana).

### Member 4 — Generative AI: Template 2 (Dana Aldhalaan)
- Design and document Prompt Template 2 (Individual Executive Risk Summary).
- Test it with the same three cases and save the outputs.
- Testing framework and analysis: quantitative metrics, simulated reviewer, and the qualitative and quantitative analysis of both templates (Sections 17–20 of `Phase2_Generative_AI.ipynb`).
- Best prompt selection, integration plan, and ethical considerations and limitations (shared with Nouf).
- `prompt_design_rationale.md`.
  
### Member 5 — Integration + Deployment (Lina Almarouti)
- Build `pipeline.py`: `predict_patient()` links the XGBoost risk probability, the cluster segment and the GenAI briefing, using the screening threshold 0.35.
- Connect the final GenAI template (Template 1, temperature 0.2) and add caching of the LLM calls.
- Create the Groq API key and keep it out of the repository (local `.env`, Streamlit Secrets when deployed).
- Prepare `requirements.txt` and test the deployed application (published from Deema's account because the repository belongs to her).
- Update the README: dashboard link, setup, Integration Strategy and limitations.

### Member 6 — Interactive Dashboard + Visual Analytics (Lamia Alromi)
- Build the Streamlit dashboard `app.py`: sidebar inputs for the 21 indicators, risk gauge, risk segment card and key-driver chart.
- Build the Scenario Analysis tab ("what if" comparison) and the Executive Overview tab (KPIs with an adjustable referral threshold).
- Keep the wording of the dashboard consistent with the GenAI briefing and with the Phase 1 results.

## Shared Tasks

**Template Comparison & Best Template Selection**
Nouf and Dana: quantitative and qualitative comparison of the two templates, and the selection of Template 1 for the final system.

**Final Pipeline Connection**
Lina and Lamia: connect the dashboard to `pipeline.py`, format the AI briefing, and test the final application.

**Final Review & Testing**
All six members: Deema, Dalia, Nouf, Dana, Lina, and Lamia. Everyone reviewed the deployed application and the notebooks and understands the full pipeline: patient inputs, XGBoost risk probability, cluster segment, GenAI briefing, dashboard.
