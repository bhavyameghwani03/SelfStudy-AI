"""Versioned starter requirements for the owner's two career paths."""
from dataclasses import dataclass


@dataclass(frozen=True)
class RoleRequirement:
    skill_slug: str
    skill_name: str
    rationale: str
    source_url: str


REQUIREMENT_VERSION = "starter-1"
ROLE_REQUIREMENTS = {
    "AI/ML Engineer": RoleRequirement(
        "python", "Python", "Use Python to prepare data and train and evaluate models.",
        "https://scikit-learn.org/stable/getting_started.html",
    ),
    "Software Developer": RoleRequirement(
        "java", "Java", "Use Java to implement and test application logic.",
        "https://dev.java/learn/",
    ),
}
