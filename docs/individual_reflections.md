# Individual Reflections
## Lina
In Phase 1, I worked on the exploratory data analysis and the results visualizations (distributions, correlations, class balance, and model comparison charts).

In Phase 2, I worked with Lamia on the dashboard and the integration. My main task was `pipeline.py`, which connects the XGBoost model, the cluster interface and the GenAI briefing, and then deploying the app on Streamlit Community Cloud.

**What I learned.** I learned that integration is mostly about agreeing on inputs and outputs early. Once the team fixed the 21 features and the 0.35 referral threshold, the pieces fitted together. I also learned how to keep an API key out of the repository by using Streamlit Secrets, and why caching LLM responses matters when a UI reruns on every interaction.

**Challenges.** Streamlit Community Cloud requires admin rights on the repository, which a personal-account repository does not give to collaborators, so we published the app from the repository owner's account. The Groq API returned rate-limit errors until we cached responses and added a fallback message. Team review also helped us refine the wording of the interface, for example making the gauge title describe a screening probability rather than a diagnosis.

**Collaboration.** Clear role splits and regular checks with Lamia and the GenAI team saved time.

## Deema
In Phase 1, I was the coordinator. I set up the repository structure and the README, wrote the problem statement and the dataset justification, reviewed the notebooks for consistency, and built the model comparison notebook (`Phase1_Supervised_Learning.ipynb`) that led to the final model choice.

In Phase 2, I worked with Dalia on unsupervised learning. I prepared the data for clustering (target removal and scaling), implemented K-Means and chose the number of clusters, wrote the integration strategy, and provided the shared files (`cluster_interface.py`, `cluster_model.joblib`, `cluster_profiles.json`) that the GenAI and dashboard parts use.

**What I learned.** I learned that choosing the number of clusters is not only a metric decision. The elbow was not clear and the Silhouette score was highest at k = 2, but k = 3 gave groups that match low, moderate and high triage priority, so domain meaning decided the final choice. I also learned to fit the scaler and the clustering model on the training split only, so that the before/after comparison with the Phase 1 model stays fair.

**Challenges.** Most features are binary, so K-Means distances are only approximate and the clusters overlap (low Silhouette). Adding the cluster label to XGBoost made almost no difference, which was surprising at first. It led us to use the clusters as context for the dashboard and the GenAI briefing instead of as a model feature. As coordinator, keeping six notebooks consistent in structure and wording took more time than expected.

**Collaboration.** Sharing one data preparation and one evaluation function with Dalia meant that both algorithms were compared on identical data. Agreeing early on the format of `cluster_interface.py` made it easy for the GenAI and dashboard members to use our results.



## Dalia

**Phase 1.** In Phase 1, I worked on implementing and evaluating the Random Forest model, including hyperparameter tuning and feature importance analysis.

**Phase 2.** In Phase 2, I implemented GMM and explored the number of components using BIC. I evaluated its performance using different clustering metrics and compared the results with K-Means. I also developed a reusable cluster profiling function, created visualizations, and analysed the characteristics of the clusters. Finally, I prepared the cluster profiles and descriptions in `cluster_profiles.json` for the GenAI and dashboard components.

**What I learned.** I learned how to apply GMM to real-world data, select the number of clusters, and interpret clustering results. I also learned that evaluation metrics alone are not enough to determine the best clustering algorithm, especially when clusters have imbalanced sizes.

**Challenges.** One of the main challenges was that GMM had singular covariance matrices because most features were binary, which required using regularization (`reg_covar`). Another challenge was the imbalanced cluster sizes and the difficulty of selecting the number of components because the BIC score kept decreasing. Comparing GMM with K-Means helped us understand these limitations and select the more interpretable solution.

**Collaboration.** Working with Deema on comparing GMM and K-Means using a shared evaluation approach ensured that both algorithms were evaluated consistently. I also developed reusable cluster profiles and descriptions, and coordinated the output format to help the GenAI and dashboard members use our results.


## Dana
In Phase 1, I was responsible for the preprocessing and data pipeline. I cleaned the dataset, scaled the features, split it into training and test sets, and produced `preprocessed_data.csv`, which the team used to train and compare the supervised models.

In Phase 2, I worked on the Generative AI component with Nouf. I designed Prompt Template 2, built the testing framework (quantitative metrics and a simulated reviewer), and wrote the qualitative and quantitative analysis of the two templates (Sections 17–20 of `Phase2_Generative_AI.ipynb`). Nouf and I shared the selection of Template 1, the integration plan, and the ethical considerations and limitations. I also wrote `prompt_design_rationale.md`.

**What I learned.** This project gave me a much fuller understanding of the whole machine learning process: starting from the data and the exploratory analysis, through preprocessing and model training, to comparing and testing the results, and finally connecting the model to a Generative AI component and a dashboard. Working on the preprocessing showed me how much it matters for the final results: models can only learn well when we give them clean, ready, and consistent data, and mistakes at this stage affect everything after it. I also learned which problems we should look for in the data (such as missing values, duplicates, features on different scales, and unbalanced classes) and how to handle them (for example by cleaning, scaling, and splitting the data correctly before training).

In Phase 2, I learned that a prompt should be judged by reading its outputs against its own rules, not only by scores. Both templates received high scores from the automated reviewer, but reading the outputs showed that Template 2 added actions that were not in the screening result (for example, a referral and a management plan), while Template 1 only restated the screening result. I also learned that LLM outputs vary between runs even at a low temperature, so the numbers have to be reported together with this limitation.

**Challenges.** In the preprocessing, there is often more than one possible solution, and people disagree about which one is right. For every decision I made, I tried to find a justification and to research whether it was the best choice for our situation, instead of applying a default step. In the prompt templates, the challenge was finding the best way to write the prompts (prompt engineering) so that the output stays clear and follows the rules. The outputs also changed from run to run, which made it hard to compare the templates fairly, and the Groq API returned rate-limit errors during testing, so we added retries. Finally, the top indicators passed to the prompt are global model feature importances, so both templates sometimes described them as the patient's own conditions. Because the margin between the templates was small and each case was run once, we documented this limitation in the notebook instead of presenting the result as final proof.

**Collaboration.** Splitting the work with Nouf (Template 1 design on her side, testing and analysis on mine) and agreeing on the same three test cases made the two templates directly comparable. Team review of the prompt and the integration code kept the notebook and `pipeline.py` consistent.

## Nouf



In Phase 1, I was responsible for the Logistic Regression model as part of the supervised learning component. I trained and evaluated the model, applied 5-fold cross-validation, performed hyperparameter tuning using GridSearchCV, and analyzed the model using evaluation metrics, the confusion matrix, ROC curve, coefficient interpretation, and misclassification analysis. This helped me understand not only how to train a classification model, but also how to evaluate its strengths, limitations, and suitability for a healthcare screening system.

In Phase 2, I worked on the Generative AI component, mainly **Prompt Template 1 – Individual Patient Risk Briefing**. I designed the prompt structure, connected it to the `gpt-oss-20b` model through GroqCloud, and handled the API configuration securely using environment variables. I also tested the prompt on three different risk cases, saved the generated outputs, and refined the prompt rules after identifying unsupported medical recommendations in the initial responses.

**What I Learned.** I learned how prompt engineering can affect the safety, clarity, and consistency of Generative AI outputs. I also learned how to integrate an external LLM API into an ML pipeline and how important it is to separate the supervised model prediction from the cluster-level information. From Phase 1, I learned how to interpret Logistic Regression results and evaluate a model using several metrics rather than relying only on accuracy.

**Challenges.** One of the main challenges in Phase 2 was preventing the Generative AI model from adding unsupported medical advice or treating cluster characteristics as if they applied directly to the individual patient. We addressed this by refining the prompt with stricter rules and testing it again. Another challenge was configuring the API securely and making sure the key was not exposed in the repository.

**Collaboration.** I worked closely with Dana on the Generative AI component, where we designed, tested, and compared the two prompt templates. I also coordinated with the rest of the team to make sure the GenAI prompt received the correct outputs from the supervised and clustering components for final integration.

## Lamia

In Phase 1, I was responsible for training the XGBoost model as part of the supervised learning component. I worked on fitting the model using the prepared dataset, reviewing its performance, and contributing to the comparison between the supervised learning models used in the project.


In Phase 2, I worked with Lina on the dashboard and integration of the project components. This helped me understand how the different parts of the system connect together and how machine learning results can be presented clearly in a final interface.

**What I Learned.** Through both phases, I gained practical experience in model training, evaluation, and system integration\. I also learned how important it is to keep the inputs and outputs of different components consistent so that they can work together correctly\.

**Challenges.** One of the main challenges was ensuring that the different components developed by different team members worked correctly together during integration. We also needed to review the interface carefully so that the results were clear and easy to understand.

**Collaboration.** Working closely with the team helped us solve integration issues more efficiently\. Clear task distribution and regular communication made it easier to coordinate our work and keep the project organized\.
