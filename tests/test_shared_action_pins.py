"""A workflow-only Dependabot bump must flag every affected template copy."""

from unittest.mock import patch

import pytest

import validate_templates


TITLE_ACTION = "amannn/action-semantic-pull-request"
TITLE_OLD = "2252a14e810aa9b85c2d560bd7070c802206ecf6"
TITLE_NEW = "c5e23b7e584519ee15caa684cf60d056aa9f035f"
TOKEN_ACTION = "actions/create-github-app-token"
TOKEN_OLD = "64ab729a6294000f5aa4a4bc0b73d1f32bc45510"
TOKEN_NEW = "f418cff399f7aef4c2f0ad47e25ca7a6abbdd6fc"


def _workflow(action, sha, version):
    return (
        "jobs:\n"
        "  example:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        f"      - uses: {action}@{sha} # {version}\n"
    )


@pytest.mark.parametrize(
    ("name", "action", "old_sha", "old_version", "new_sha", "new_version", "template_names"),
    [
        (
            "pr-title-check.yml", TITLE_ACTION, TITLE_OLD, "v6.1.2", TITLE_NEW, "v6.1.3",
            ("pr-title-check.yml",),
        ),
        (
            "release-please.yml", TOKEN_ACTION, TOKEN_OLD, "v3.3.0", TOKEN_NEW, "v3.4.0",
            ("release-please-gated.yml", "release-please-nextjs.yml", "release-please-simple.yml"),
        ),
    ],
    ids=["313-title-check", "314-release-token"],
)
def test_workflow_only_bump_names_each_stale_template(
    name, action, old_sha, old_version, new_sha, new_version, template_names
):
    workflow_path = f".github/workflows/{name}"
    workflows = {workflow_path: _workflow(action, new_sha, new_version)}
    templates = {
        f"templates/{name}": _workflow(action, old_sha, old_version) for name in template_names
    }
    errors = validate_templates.check_shared_action_pins(workflows, templates)

    assert [error.split(":", 1)[0] for error in errors] == sorted(templates)
    assert all(f"{action}@{old_sha}" in error for error in errors)
    assert all(f"{action}@{new_sha} in {workflow_path}" in error for error in errors)

    synced = dict.fromkeys(templates, workflows[workflow_path])
    assert validate_templates.check_shared_action_pins(workflows, synced) == []


def test_an_exemption_covers_only_the_recorded_difference():
    workflow_path = ".github/workflows/release-please.yml"
    template_path = "templates/release-please-simple.yml"
    workflows = {workflow_path: _workflow(TOKEN_ACTION, TOKEN_NEW, "v3.4.0")}
    templates = {template_path: _workflow(TOKEN_ACTION, TOKEN_OLD, "v3.3.0")}
    exemption = (TOKEN_ACTION, template_path, TOKEN_OLD, TOKEN_NEW)

    with patch.dict(validate_templates.SHARED_ACTION_PIN_EXEMPTIONS, {exemption: "Fixture compatibility"}):
        assert validate_templates.check_shared_action_pins(workflows, templates) == []
        other_template = "templates/release-please-gated.yml"
        templates[other_template] = templates[template_path]
        errors = validate_templates.check_shared_action_pins(workflows, templates)
        assert [error.split(":", 1)[0] for error in errors] == [other_template]
        workflows[workflow_path] = _workflow(TOKEN_ACTION, "a" * 40, "v3.5.0")
        assert len(validate_templates.check_shared_action_pins(workflows, templates)) == 2


def test_a_matching_workflow_pin_does_not_hide_a_bump_in_another_workflow():
    workflows = {
        ".github/workflows/release-please.yml": _workflow(TOKEN_ACTION, TOKEN_NEW, "v3.4.0"),
        ".github/workflows/another.yml": _workflow(TOKEN_ACTION, TOKEN_OLD, "v3.3.0"),
    }
    templates = {
        "templates/release-please-simple.yml": _workflow(TOKEN_ACTION, TOKEN_OLD, "v3.3.0"),
    }
    errors = validate_templates.check_shared_action_pins(workflows, templates)

    assert len(errors) == 1
    assert ".github/workflows/release-please.yml" in errors[0]


def test_only_job_and_step_action_references_are_compared():
    ref = f"{TITLE_ACTION}@{TITLE_NEW}"
    quoted = _workflow(TITLE_ACTION, TITLE_NEW, "v6.1.3").replace(ref, f"'{ref}'")
    workflows = {".github/workflows/pr-title-check.yml": quoted}
    templates = {"templates/pr-title-check.yml": _workflow(TITLE_ACTION, TITLE_OLD, "v6.1.2")}
    assert len(validate_templates.check_shared_action_pins(workflows, templates)) == 1

    templates["templates/pr-title-check.yml"] = (
        "jobs:\n"
        "  example:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      - run: |\n"
        f"          uses: {TITLE_ACTION}@{TITLE_OLD} # v6.1.2\n"
    )
    assert validate_templates.check_shared_action_pins(workflows, templates) == []
