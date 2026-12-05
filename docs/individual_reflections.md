# Individual Reflections
## Lina
In Phase 2 I worked with Lamia on the dashboard and the integration. My main task was `pipeline.py`, which connects the XGBoost model, the cluster interface and the GenAI briefing, and then deploying the app on Streamlit Community Cloud.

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
_To be added by Lamia._
