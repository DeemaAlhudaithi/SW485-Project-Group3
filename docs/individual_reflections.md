# Individual Reflections
## Lina
In Phase 1, I worked on the exploratory data analysis and the results visualizations (distributions, correlations, class balance, and model comparison charts).

In Phase 2, I worked with Lamia on the dashboard and the integration. My main task was `pipeline.py`, which connects the XGBoost model, the cluster interface and the GenAI briefing, and then deploying the app on Streamlit Community Cloud.

**What I learned.** I learned that integration is mostly about agreeing on inputs and outputs early. Once the team fixed the 21 features and the 0.35 referral threshold, the pieces fitted together. I also learned how to keep an API key out of the repository by using Streamlit Secrets, and why caching LLM responses matters when a UI reruns on every interaction.

**Challenges.** Streamlit Community Cloud requires admin rights on the repository, which a personal-account repository does not give to collaborators, so we published the app from the repository owner's account. The Groq API returned rate-limit errors until we cached responses and added a fallback message. Team review also helped us refine the wording of the interface, for example making the gauge title describe a screening probability rather than a diagnosis.

**Collaboration.** Clear role splits and regular checks with Lamia and the GenAI team saved time.

## Deema
_To be added by Deema._

## Dalia
_To be added by Dalia._

## Dana
_To be added by Dana._

## Nouf
_To be added by Nouf._

## Lamia

In Phase 1, I was responsible for training the XGBoost model as part of the supervised learning component. I worked on fitting the model using the prepared dataset, reviewing its performance, and contributing to the comparison between the supervised learning models used in the project.


In Phase 2, I worked with Lina on the dashboard and integration of the project components. This helped me understand how the different parts of the system connect together and how machine learning results can be presented clearly in a final interface.

**What I Learned.** Through both phases, I gained practical experience in model training, evaluation, and system integration\. I also learned how important it is to keep the inputs and outputs of different components consistent so that they can work together correctly\.

**Challenges.** One of the main challenges was ensuring that the different components developed by different team members worked correctly together during integration. We also needed to review the interface carefully so that the results were clear and easy to understand.

**Collaboration.** Working closely with the team helped us solve integration issues more efficiently\. Clear task distribution and regular communication made it easier to coordinate our work and keep the project organized\.
