"""Governed registry for the VISION IA PREMIUM platform ecosystem.

This registry describes product boundaries and acceptance gates. It does not
claim that a platform is deployed or operational merely because it is listed.
A platform may be marked operational only after its runtime health checks,
security checks, integration tests, and owner acceptance have been recorded.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class PlatformStatus(str, Enum):
    DESIGNED = "designed"
    BUILDING = "building"
    TESTING = "testing"
    OPERATIONAL = "operational"
    PAUSED = "paused"


@dataclass(frozen=True)
class PlatformSpec:
    key: str
    name: str
    purpose: str
    core_capabilities: tuple[str, ...]
    dependencies: tuple[str, ...]
    acceptance_gates: tuple[str, ...]
    status: PlatformStatus = PlatformStatus.DESIGNED


PLATFORMS: tuple[PlatformSpec, ...] = (
    PlatformSpec(
        "ai-starts-here", "AI STARTS HERE",
        "Apprendre l'intelligence artificielle avec des parcours progressifs.",
        ("learning_paths", "lessons", "progress_tracking", "assessments"),
        ("global-ai-core", "knowledge-os"),
        ("content_review", "learner_progress_tests", "accessibility_review"),
    ),
    PlatformSpec(
        "build-ai", "BUILD AI",
        "Concevoir et prototyper des applications No-Code assistées par IA.",
        ("project_builder", "templates", "prototype_workspace", "deployment_guides"),
        ("global-ai-core", "connect-hub", "knowledge-os"),
        ("project_isolation_tests", "generated_output_tests", "permission_tests"),
    ),
    PlatformSpec(
        "flow-os", "FLOW OS",
        "Concevoir, valider et superviser des automatisations.",
        ("workflow_registry", "approval_gate", "execution_tracking", "retry_policy"),
        ("global-ai-core", "connect-hub", "knowledge-os"),
        ("approval_enforcement_tests", "idempotency_tests", "failure_recovery_tests"),
    ),
    PlatformSpec(
        "career-os", "CAREER OS",
        "Relier compétences, apprentissage, formation et opportunités professionnelles.",
        ("skills_profile", "learning_plan", "opportunity_matching", "portfolio"),
        ("global-ai-core", "ai-starts-here", "knowledge-os"),
        ("privacy_review", "matching_quality_tests", "user_control_tests"),
    ),
    PlatformSpec(
        "omnix", "OMNIX",
        "Accompagner la création et la gestion de contenus musicaux et multimédias.",
        ("creator_workspace", "media_catalog", "project_collaboration", "publishing_workflow"),
        ("global-ai-core", "connect-hub", "global-play"),
        ("rights_and_consent_review", "media_processing_tests", "publishing_approval_tests"),
    ),
    PlatformSpec(
        "connect-hub", "CONNECT HUB",
        "Gérer les connexions autorisées entre applications et services.",
        ("connector_registry", "scoped_permissions", "credential_references", "connection_health"),
        ("global-ai-core", "flow-os"),
        ("least_privilege_tests", "secret_handling_review", "connector_contract_tests"),
    ),
    PlatformSpec(
        "knowledge-os", "KNOWLEDGE OS",
        "Organiser, rechercher et gouverner les connaissances et documents.",
        ("document_catalog", "search", "provenance", "retention_controls"),
        ("global-ai-core",),
        ("tenant_isolation_tests", "source_provenance_tests", "retention_tests"),
    ),
    PlatformSpec(
        "global-play", "GLOBAL PLAY",
        "Découvrir, partager et distribuer des créations et des ressources communautaires.",
        ("creator_profiles", "discovery", "community_spaces", "distribution_controls"),
        ("global-ai-core", "omnix", "career-os"),
        ("moderation_review", "consent_and_rights_tests", "abuse_prevention_tests"),
    ),
)

GLOBAL_AI_CORE_SERVICES: tuple[str, ...] = (
    "identity_and_authentication",
    "authorization_and_policy",
    "agent_orchestration",
    "model_gateway",
    "event_and_audit_log",
    "connector_gateway",
    "workflow_approval",
    "observability",
    "data_governance",
)


def list_platforms() -> tuple[PlatformSpec, ...]:
    """Return all platform specifications in stable product order."""
    return PLATFORMS


def get_platform(key: str) -> PlatformSpec | None:
    """Find a platform by its stable key."""
    normalized = key.strip().casefold()
    return next((item for item in PLATFORMS if item.key == normalized), None)


def validate_registry() -> tuple[str, ...]:
    """Return structural registry errors; an empty tuple means valid metadata."""
    errors: list[str] = []
    keys = [item.key for item in PLATFORMS]
    if len(keys) != len(set(keys)):
        errors.append("Platform keys must be unique.")
    for item in PLATFORMS:
        if not item.key or not item.name or not item.purpose:
            errors.append("Every platform needs a key, name, and purpose.")
        if not item.core_capabilities:
            errors.append(f"{item.key}: at least one core capability is required.")
        if not item.acceptance_gates:
            errors.append(f"{item.key}: acceptance gates are required.")
        if item.status == PlatformStatus.OPERATIONAL:
            errors.append(
                f"{item.key}: operational status requires runtime evidence; "
                "static registry metadata cannot certify it."
            )
    return tuple(errors)
