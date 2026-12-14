"""Visibility is explicit in offline commands. Repository policy details stay local."""

import subprocess

import pytest

import bootstrap


def policy(private):
    cfg = dict(name="sample", repo_type="simple", postgres=False, private=private)
    return {"SECURITY.md": bootstrap.generate_files(cfg)["SECURITY.md"]}


@pytest.mark.parametrize("private", [True, False])
def test_check_adopt_and_visibility_change(tmp_path, private):
    files = policy(private)
    rel = "SECURITY.md"
    path = tmp_path / rel
    assert bootstrap.compare_repository(tmp_path, files)[rel][0] == "missing"
    assert not path.exists()
    assert ("wrote", rel, "") in bootstrap.adopt_repository(tmp_path, files)
    expected = files[rel]
    assert path.read_text() == expected
    assert ("Contact the repository owner privately" in expected) == private
    assert ("Report a vulnerability" in expected) != private
    assert "@" not in expected
    local = expected.replace("Security fixes target `main`.", "The latest release only.") + "\n## Scope\n\nApp only.\n"
    path.write_text(local)
    assert bootstrap.compare_repository(tmp_path, files)[rel][0] == "same"
    assert bootstrap.adopt_repository(tmp_path, files) == []
    other = policy(not private)
    assert bootstrap.compare_repository(tmp_path, other)[rel][0] == "own"
    assert bootstrap.adopt_repository(tmp_path, other)[0][0] == "kept"
    assert path.read_text() == local


@pytest.mark.parametrize("rel", ["SECURITY.md", ".github/SECURITY.md", "docs/security.md", "Security.md"])
def test_existing_channel_is_never_replaced_or_shadowed(tmp_path, rel):
    path = tmp_path / rel
    path.parent.mkdir(exist_ok=True)
    path.write_text("Local terms\n")
    before = set(tmp_path.rglob("*"))
    assert bootstrap.adopt_repository(tmp_path, policy(True))[0][0] == "kept"
    assert set(tmp_path.rglob("*")) == before
    assert path.read_text() == "Local terms\n"


@pytest.mark.parametrize("rel", ["SECURITY.md", ".github", "docs"])
def test_links_refused(tmp_path, rel):
    (tmp_path / rel).symlink_to(tmp_path / "absent")
    assert bootstrap.adopt_repository(tmp_path, policy(False))[0][0] == "refused"
    assert not (tmp_path / "SECURITY.md").exists()


def test_ignored_policy_refused(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / ".gitignore").write_text("SECURITY.md\n")
    assert bootstrap.adopt_repository(tmp_path, policy(True))[0][0] == "refused"
    assert not (tmp_path / "SECURITY.md").exists()


@pytest.mark.parametrize("flag,private", [("--public", False), ("--private", True), ("", None)])
def test_existing_checkout_requires_visibility_for_policy(tmp_path, flag, private):
    for mode in ("--check", "--adopt"):
        args = bootstrap.build_parser().parse_args([mode, str(tmp_path), "--type", "simple", *flag.split()])
        cfg = bootstrap.existing_repository_config(args)
        assert cfg["private"] is private
        assert ("SECURITY.md" in bootstrap.generate_files(cfg)) == (private is not None)


@pytest.mark.parametrize("gap", ["", "\n"])
def test_empty_supported_versions_needs_review(tmp_path, gap):
    files = policy(True)
    rel = "SECURITY.md"
    policy_text = files[rel].split("## Supported versions")[0]
    (tmp_path / rel).write_text(policy_text + "## Supported versions\n" + gap + "## Scope\n\nApp only.\n")
    state, detail = bootstrap.compare_repository(tmp_path, files)[rel]
    assert state == "own" and "Supported versions" in detail


@pytest.mark.parametrize("suffix", ["", "\n## Scope\n\nApp only.\n", "\n## Supported versions"])
def test_missing_support_heading_needs_review(tmp_path, suffix):
    files = policy(True)
    rel = "SECURITY.md"
    (tmp_path / rel).write_text(files[rel].split("## Supported versions")[0].rstrip() + "\n" + suffix)
    state, detail = bootstrap.compare_repository(tmp_path, files)[rel]
    assert state == "own" and "Supported versions" in detail


def test_policy_precedence_and_no_shadowing(tmp_path):
    files = policy(True)
    rel = "SECURITY.md"
    docs = tmp_path / "docs" / rel
    docs.parent.mkdir()
    docs.write_text("Local policy\n")
    assert "docs/SECURITY.md" in bootstrap.compare_repository(tmp_path, files)[rel][1]
    root = tmp_path / rel
    root.write_text(files[rel])
    assert bootstrap.compare_repository(tmp_path, files)[rel][0] == "same"
    override = tmp_path / ".github" / rel
    override.parent.mkdir()
    override.write_text("Other policy\n")
    assert ".github/SECURITY.md" in bootstrap.compare_repository(tmp_path, files)[rel][1]
    assert bootstrap.adopt_repository(tmp_path, files)[0][0] == "kept"
    assert (root.read_text(), docs.read_text(), override.read_text()) == (files[rel], "Local policy\n", "Other policy\n")


def test_skipped_policy_uses_normal_notice_output(capsys):
    bootstrap._policy_notice({"private": None})
    output = capsys.readouterr()
    assert output.out.startswith("  notice: skipping SECURITY.md")
    assert "--private" in output.out and "--public" in output.out
    assert not output.err
    for visibility in (True, False):
        bootstrap._policy_notice({"private": visibility})
    assert not capsys.readouterr().out
