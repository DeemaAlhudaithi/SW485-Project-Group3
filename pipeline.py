"""
pipeline.py — integration layer (Phase 2, Part C).

One function, predict_patient(), connects:
  1. Supervised model (XGBoost)            -> risk probability
  2. Clustering (cluster_interface.py)     -> risk segment
  3. GenAI summary (Part B)                -> plain-language text

The dashboard (app.py) only calls predict_patient() and displays the returned dict.
Run the app from the repository root folder.
"""

import os
import threading
from pathlib import Path

import joblib
import pandas as pd

from Unsupervised_Learning.cluster_interface import assign_cluster, get_segment_info

_ROOT = Path(__file__).resolve().parent

# Screening threshold (instead of the default 0.5): a missed at-risk person costs more
# than an extra referral. Test set: Recall ~90.6%, Precision ~68.1%
# (see Phase1_Supervised_Learning.ipynb, Section 6.1).
THRESHOLD = 0.35

# The 21 features, in the same order used in training.
FEATURE_NAMES = [
    "HighBP", "HighChol", "CholCheck", "BMI", "Smoker", "Stroke",
    "HeartDiseaseorAttack", "PhysActivity", "Fruits", "Veggies",
    "HvyAlcoholConsump", "AnyHealthcare", "NoDocbcCost", "GenHlth",
    "MentHlth", "PhysHlth", "DiffWalk", "Sex", "Age", "Education", "Income",
]

# Values used for features the dashboard does not ask for (median of Dataset/train_data.csv).
DEFAULTS = {
    "HighBP": 1, "HighChol": 1, "CholCheck": 1, "BMI": 29, "Smoker": 0, "Stroke": 0,
    "HeartDiseaseorAttack": 0, "PhysActivity": 1, "Fruits": 1, "Veggies": 1,
    "HvyAlcoholConsump": 0, "AnyHealthcare": 1, "NoDocbcCost": 0, "GenHlth": 3,
    "MentHlth": 0, "PhysHlth": 0, "DiffWalk": 0, "Sex": 0, "Age": 9,
    "Education": 5, "Income": 6,
}

GENAI_FALLBACK = (
    "AI summary is not available right now. This tool is a screening aid, not a diagnosis. "
    "Please discuss your result with a healthcare professional."
)

_MODEL = joblib.load(_ROOT / "Supervised_Learning" / "models" / "xgboost_model.joblib")


# Same wording as Template 1 in Generative_AI/Phase2_Generative_AI.ipynb, section 3 (keep in sync).
PROMPT_TEMPLATE_1 = """
# Role
You are an assistant for a healthcare screening decision-support system.
You explain the outputs of existing machine learning models for one individual patient.

# Rules
- Do not make an independent medical diagnosis or describe the result as confirmed.
- Use only the information inside <patient_data>. Do not add facts that are not given.
- Do not name specific tests, referrals, medications or symptoms; suggest only general follow-up with a healthcare professional.
- Never use "you" or "your"; always write "the patient".
- Describe the screening result exactly as given; do not rephrase it as an action the patient received.
- State the probability value in the Screening Summary.
- Write the contributing indicators in plain words.
- Distinguish clearly between the individual screening probability and the cluster-level profile.
- Use clear, non-technical language.
- Use the section titles exactly as numbered below, in plain text without bold formatting.
- In "Suggested Follow-up Considerations", do not introduce any new action. Only restate the follow-up implied by the provided screening result in clear language.


# Patient data
<patient_data>
- Screening result: {prediction}
- Probability of a positive screening result: {probability}
- Key contributing indicators: {top_features}
- Risk segment: {cluster_segment}
- Cluster profile: {cluster_profile}
</patient_data>

# Output format
Write a briefing of under 180 words with exactly these sections, and no extra text before or after:
1. Screening Summary
2. Key Contributing Indicators
3. Risk Segment Context
4. Suggested Follow-up Considerations
"""

GENAI_MODEL = "openai/gpt-oss-20b"          # same model as the GenAI notebook (served by Groq)
GENAI_BASE_URL = "https://api.groq.com/openai/v1"
GENAI_TEMPERATURE = 0.2                     # same setting used in all notebook tests

# Cache of successful LLM answers, keyed by the final prompt text (failures are never cached).
# Streamlit reruns the script on every widget change; without this, each rerun would call Groq.
_GENAI_CACHE = {}
_GENAI_CACHE_LOCK = threading.Lock()
_GENAI_CACHE_MAX = 256


def _get_api_key():
    """GROQ_API_KEY from the environment/.env (local) or Streamlit secrets (deployed)."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    key = os.getenv("GROQ_API_KEY")
    if not key:
        try:
            import streamlit as st
            key = st.secrets.get("GROQ_API_KEY")
        except Exception:
            key = None
    return key


def _top_features(n: int = 3) -> str:
    """Global top-n features of the XGBoost model used for predictions."""
    fi = pd.Series(_MODEL.feature_importances_, index=FEATURE_NAMES)
    return ", ".join(fi.sort_values(ascending=False).head(n).index)


def get_genai_text(risk_probability: float, cluster_name: str, cluster_description: str,
                   patient: dict) -> str:
    """Fill Prompt Template 1 and call the LLM. Any failure returns GENAI_FALLBACK."""
    try:
        prompt = PROMPT_TEMPLATE_1.format(
            prediction=("Further clinical assessment recommended"
                        if risk_probability >= THRESHOLD else "Routine follow-up"),
            probability=f"{risk_probability:.0%}",
            top_features=_top_features(),
            cluster_segment=cluster_name,
            cluster_profile=cluster_description,
        )
        with _GENAI_CACHE_LOCK:
            cached = _GENAI_CACHE.get(prompt)
        if cached:
            return cached

        api_key = _get_api_key()
        if not api_key:
            return GENAI_FALLBACK
        from openai import OpenAI
        client = OpenAI(api_key=api_key, base_url=GENAI_BASE_URL, timeout=30)
        response = client.responses.create(
            model=GENAI_MODEL, input=prompt, temperature=GENAI_TEMPERATURE
        )
        text = (response.output_text or "").strip()
        if not text:
            return GENAI_FALLBACK
        with _GENAI_CACHE_LOCK:
            if len(_GENAI_CACHE) >= _GENAI_CACHE_MAX:
                _GENAI_CACHE.clear()
            _GENAI_CACHE[prompt] = text
        return text
    except Exception:
        return GENAI_FALLBACK


def predict_patient(user_inputs: dict) -> dict:
    """user_inputs: any subset of the 21 features (original, unscaled values)."""
    patient = {**DEFAULTS, **user_inputs}
    x = pd.DataFrame([patient])[FEATURE_NAMES]

    risk = float(_MODEL.predict_proba(x)[0, 1])
    cluster_id, _ = assign_cluster(patient)
    info = get_segment_info(cluster_id)

    return {
        "risk_probability": risk,
        "threshold": THRESHOLD,
        "high_risk": risk >= THRESHOLD,
        "cluster_id": cluster_id,
        "cluster_name": info["segment"],
        "cluster_description": info["description"],
        "cluster_size_pct": info["size_pct"],
        "cluster_diabetic_pct": info["diabetic_pct"],
        "genai_text": get_genai_text(risk, info["segment"], info["description"], patient),
    }


if __name__ == "__main__":
    print(predict_patient({"BMI": 33, "HighBP": 1, "GenHlth": 4, "Age": 10}))
