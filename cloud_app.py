"""Streamlit Community Cloud entry point for the private CineCue demo."""

import os
from pathlib import Path
import runpy
import sys

import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from cinecue.hub import DEFAULT_REPO, download_models  # noqa: E402

MODEL = "recommender-32m.pkl"
RELEASE = "models-2026-11-28"
MODEL_SHA256 = "73fbbfa295d1c73fe726073c80bba453aea1401970a565bd6c00c40e2d1f41af"


def load_cloud_secrets():
    """Expose the two deployment secrets to the existing account and model code."""
    for key in ("DATABASE_URL", "GITHUB_TOKEN"):
        try:
            value = st.secrets.get(key)
        except FileNotFoundError:
            value = None
        if value:
            os.environ[key] = value


@st.cache_resource(show_spinner="Preparing the 32M movie catalog. The first start can take a few minutes.")
def prepare_model(folder):
    present = download_models(folder, DEFAULT_REPO, (MODEL,), release_tag=RELEASE,
                              checksums={MODEL: MODEL_SHA256})
    if not present:
        raise FileNotFoundError("The release did not supply the verified 32M model.")
    return present[0]


load_cloud_secrets()
os.environ["CINECUE_HOSTED"] = "1"
if not os.environ.get("DATABASE_URL", "").strip():
    st.error("CineCue accounts are awaiting database setup.")
    st.stop()

try:
    prepare_model(ROOT / "artifacts")
except (OSError, ValueError):
    st.error("The 32M movie catalog is unavailable. Check the private release and its GitHub read token.")
    st.stop()

runpy.run_path(str(ROOT / "app.py"), run_name="__main__")
