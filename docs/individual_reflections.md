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
_To be added by Dalia._

## Dana
_To be added by Dana._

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
