"""Regression tests for whole-word skill matching and ATS scorer wiring."""
from agents.nodes.gap_analyst import _has_phrase, _skill_match
from agents.nodes.supervisor import PIPELINE_ORDER

RESUME = (
    "Built a FastAPI service. Automated weekly reporting with SQL and Pandas. "
    "Fine-tuned a Hugging Face transformer; results improved; tested data sets."
)
SKILLS = ["Python", "SQL", "FastAPI", "Hugging Face Transformers", "Docker"]


def test_short_alias_does_not_match_inside_words():
    # "ts" (TypeScript alias) appears inside "results"/"sets" but is not a skill there.
    assert _skill_match("TypeScript", RESUME, SKILLS) == "miss"


def test_has_phrase_is_whole_word():
    assert _has_phrase("sql", "strong sql skills")
    assert not _has_phrase("sql", "postgresql database")
    assert not _has_phrase("ts", "results")


def test_real_skills_still_match():
    assert _skill_match("Python", RESUME, SKILLS) == "match"
    assert _skill_match("FastAPI", RESUME, SKILLS) == "match"
    assert _skill_match("SQL", RESUME, SKILLS) == "match"


def test_ats_scorer_runs_last_in_pipeline():
    assert PIPELINE_ORDER[-1] == "ats_scorer"
