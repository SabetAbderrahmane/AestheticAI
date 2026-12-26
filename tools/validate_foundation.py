"""Offline Phase 0A governance checks; no model imports or workload execution."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
REMOTE = "https://github.com/SabetAbderrahmane/AestheticAI.git"
TAG = "v0.0.1-foundation"
LICENSE_HASH = "6497633ec5b9a75bbf7876606cd0e8dcc3da4b90ae8f026e04d10cad8b0044d9"
UPSTREAM_HASH = "2090f6c6012b88de074e5c60de0a0fcd54bccae4b6250be747ebe0e90c9dfb71"
LEAVES = [
    "frontend", "backend", "ml/configs", "ml/datasets/raw",
    "ml/datasets/processed", "ml/datasets/manifests", "ml/datasets/schemas",
    "ml/src", "ml/scripts", "ml/tests", "ml/runs", "ml/exported_weights",
    "benchmarks/scenarios", "benchmarks/results", "benchmarks/reports",
    "storage", "tests",
]
DOCS = [
    "ARCHITECTURE", "PHASE_PLAN", "EXPERIMENTS", "DATASETS", "COMPUTE_BUDGET",
    "HISTORICAL_ENGINEERING", "DECISIONS", "PRIVACY", "API_CONTRACTS",
    "DATABASE_SCHEMA", "PHASE_STATUS", "SOURCES", "ENVIRONMENT",
    "WORKSPACE_INVENTORY", "VALIDATION", "PHASE_0A_REPORT", "RELOCATION_REPORT",
    "STORAGE_PLAN", "LICENSE_PROVENANCE",
]
REQUIRED = [
    "AGENTS.md", "README.md", ".gitignore", ".gitattributes", ".env.example",
    "LICENSE", "THIRD_PARTY_NOTICES.md", "tools/validate_foundation.py",
] + [f"docs/{name}.md" for name in DOCS]
EXPERIMENTS = [
    "EXP-C01", "EXP-C02", "EXP-S01", "EXP-S02", "EXP-S03", "EXP-O01",
    "EXP-O02", "EXP-O03", "EXP-O04", "EXP-J01", "EXP-J02", "EXP-J03",
    "EXP-P01", "EXP-P02", "EXP-P03", "EXP-U01",
]
PRIVATE_REQUIRED = [
    "docs/evidence/source_inventory.json", "docs/private/pre-publication/manifest.json",
    ".env.local",
]


def git(*args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args], input=data, capture_output=True, timeout=30,
    )


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def names(raw: bytes) -> list[str]:
    return sorted({item.decode("utf-8") for item in raw.split(b"\0") if item})


def candidates() -> list[str]:
    result = git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    if result.returncode:
        raise RuntimeError("Cannot enumerate Git candidates")
    return names(result.stdout)


def ignore_matches(paths: list[str]) -> dict[str, bool]:
    result = git("check-ignore", "--no-index", "-v", "-z", "--stdin",
                 data=b"\0".join(p.encode() for p in paths) + b"\0")
    if result.returncode not in (0, 1):
        raise RuntimeError("Git ignore query failed")
    fields = result.stdout.decode().split("\0")
    return {fields[i + 3]: not fields[i + 2].startswith("!")
            for i in range(0, len(fields) - 1, 4)}


def env_values(path: Path) -> dict[str, str]:
    return dict(line.split("=", 1) for line in path.read_text().splitlines()
                if line and not line.startswith("#") and "=" in line)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-local-evidence", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    results = []

    def check(name, callback, private=False):
        try:
            if private and not local_available:
                state = "FAIL" if args.require_local_evidence else "SKIP"
                detail = "Owner-held provenance unavailable; no verification claimed."
            else:
                passed, detail = callback()
                state = "PASS" if passed else "FAIL"
        except Exception as exc:
            state, detail = "FAIL", str(exc)
        results.append({"name": name, "status": state, "detail": detail})

    public = candidates()
    audit = WORKSPACE / "relocation"
    local_available = all((ROOT / p).is_file() for p in PRIVATE_REQUIRED) and all(
        (audit / p).is_file() for p in ("source_manifest.json", "copy_verification.json")
    )
    prior = load(ROOT / "docs/private/pre-publication/docs/evidence/validation.json") if local_available else None
    baseline = load(audit / "source_manifest.json") if local_available else None
    source_inventory = load(ROOT / "docs/evidence/source_inventory.json") if local_available else None
    reference_root = Path(env_values(ROOT / ".env.local")["REFERENCE_DOCUMENT_ROOT"]) if local_available else None

    check("required_files", lambda: (all((ROOT / p).is_file() for p in REQUIRED), len(REQUIRED)))
    check("required_leaf_directories", lambda: (all((ROOT / p).is_dir() for p in LEAVES), len(LEAVES)))
    check("placeholder_only_implementation_directories", lambda: (
        all(sorted(x.name for x in (ROOT / p).iterdir()) == [".gitkeep"]
            and (ROOT / p / ".gitkeep").stat().st_size == 0
            for p in LEAVES if p != "ml/datasets/raw")
        and (ROOT / "ml/datasets/raw/.gitkeep").stat().st_size == 0
        and all(p.name == ".gitkeep" or (p.is_dir() and not p.is_symlink()
                    and p.name in {"deepfashion", "lapa", "celebamask-hq"})
                for p in (ROOT / "ml/datasets/raw").iterdir()),
        "Implementation/processed directories remain placeholders; only authorized ignored raw dataset roots allowed."))
    check("original_sources_unchanged", lambda: (
        all(digest(reference_root / x["filename"]) == x["sha256"] for x in source_inventory),
        "All owner-held reference hashes verified."), private=True)

    def ignores():
        if prior:
            old = next(c["detail"] for c in prior["checks"] if c["name"] == "git_ignore_protection_and_trackability")
            blocked, allowed = list(old["blocked_paths"]), list(old["allowed_paths"])
        else:
            blocked = [".env", ".env.local", ".venv/pyvenv.cfg", "node_modules/x",
                       "ml/datasets/raw/image.jpg", "ml/datasets/processed/mask.png",
                       "model.pt", "model.onnx", "checkpoints/best.json", "storage/photo.jpg",
                       "face_images/x.jpg", "face_masks/x.png", ".cache/tmp/file"]
            allowed = ["README.md", ".env.example", "ml/configs/example.yaml",
                       "ml/datasets/manifests/split.csv", "ml/datasets/schemas/labels.json",
                       "ml/runs/example/validation_metrics.json", "benchmarks/results/timing.csv"]
        newly_private = [p for p in allowed if p.startswith("docs/evidence/")]
        allowed = [p for p in allowed if p not in newly_private]
        blocked += newly_private + [
            "docs/private/source.md", "docs/private/metadata.json", "docs/evidence/source_inventory.json",
            "academic.docx", "academic.doc", "academic.pdf", "references/source.md", "relocation/audit.json",
        ]
        allowed += ["LICENSE", "THIRD_PARTY_NOTICES.md", "docs/LICENSE_PROVENANCE.md",
                    "tools/validate_foundation.py"]
        blocked, allowed = sorted(set(blocked)), sorted(set(allowed))
        matched = ignore_matches(blocked + allowed)
        bad = [p for p in blocked if not matched.get(p)] + [p for p in allowed if matched.get(p)]
        return not bad, {"blocked": len(blocked), "allowed": len(allowed), "failures": bad}

    check("git_ignore_protection_and_trackability", ignores)

    def visible():
        tracked_ignored = git("ls-files", "--cached", "--ignored", "--exclude-standard", "-z")
        invalid = [p for p in public if ignore_matches([p]).get(p)]
        return not invalid and not tracked_ignored.stdout, {"public_candidates": len(public), "invalid": invalid}

    check("all_intended_files_visible", visible)

    def text_structure():
        bad = []
        for relative in public:
            path = ROOT / relative
            text = path.read_text(encoding="utf-8")
            if path.suffix != ".md":
                continue
            if sum(line.startswith("```") for line in text.splitlines()) % 2:
                bad.append(relative + ": unbalanced fence")
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if re.match(r"https?://|mailto:", target):
                    continue
                target = target.split("#", 1)[0]
                resolved = (path.parent / target).resolve()
                if target and (not resolved.exists() or not resolved.is_relative_to(ROOT)
                               or resolved.relative_to(ROOT).as_posix() not in public):
                    bad.append(relative + ": non-public link " + target)
        return not bad, bad

    check("utf8_markdown_links_and_fences", text_structure)

    def experiments():
        text = (ROOT / "docs/EXPERIMENTS.md").read_text(encoding="utf-8")
        sections = re.findall(r"^## (EXP-[A-Z][0-9]{2})[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        fields = ["Research question", "Hypothesis", "Independent variables", "Dependent variables",
                  "Baseline", "Dataset", "Metrics", "Required artifacts", "Acceptance criteria", "Current status"]
        bad = [key for key, body in sections if any("**" + f + ":**" not in body for f in fields)
               or "**Current status:** NOT STARTED" not in body]
        return sorted(key for key, _ in sections) == sorted(EXPERIMENTS) and not bad, {"count": len(sections), "failures": bad}

    check("experiment_registry", experiments)

    def artifacts():
        bad = []
        for relative in public:
            path = ROOT / relative
            allowed = path.suffix == ".md" or path.name == ".gitkeep" or relative in (
                ".gitignore", ".gitattributes", ".env.example", "LICENSE", "tools/validate_foundation.py")
            if not allowed or path.stat().st_size > 1024 * 1024:
                bad.append(relative)
        return not bad, bad

    check("no_implementation_or_prohibited_artifacts", artifacts)

    def staging():
        dry = git("add", "--dry-run", ".")
        staged = names(git("diff", "--cached", "--name-only", "-z").stdout)
        bad = [p for p in staged if p not in public or git("show", ":" + p).stdout != (ROOT / p).read_bytes()]
        return dry.returncode == 0 and not bad, {"staged_files": len(staged), "stale_or_private": bad}

    check("dry_run_staging", staging)

    def whitespace():
        temporary = ROOT / ".cache/tmp"
        temporary.mkdir(parents=True, exist_ok=True)
        bad = []
        with tempfile.TemporaryDirectory(prefix="foundation-check-", dir=temporary) as name:
            assert Path(name).resolve().is_relative_to(temporary.resolve())
            for relative in public:
                empty = Path(name) / "empty"
                empty.write_bytes(b"")
                result = git("-c", "core.autocrlf=false", "-c", "core.safecrlf=false", "diff",
                             "--no-index", "--check", "--", str(empty), str(ROOT / relative))
                if result.stdout or result.stderr or result.returncode not in (0, 1):
                    bad.append(relative)
        return not bad, bad

    check("whitespace", whitespace)

    def git_state():
        branch = git("symbolic-ref", "--short", "HEAD").stdout.strip()
        remotes = git("remote").stdout.decode().split()
        remote_ok = not remotes or (remotes == ["origin"] and git("remote", "get-url", "origin").stdout.decode().strip() == REMOTE)
        author = git("config", "--get", "user.name").stdout.decode().strip()
        email = git("config", "--get", "user.email").stdout.decode().strip()
        username = git("config", "--get", "credential.https://github.com.username").stdout.decode().strip()
        owner_ok = author == username == "SabetAbderrahmane" and email == "93416710+SabetAbderrahmane@users.noreply.github.com"
        if not args.require_local_evidence and not local_available:
            owner_ok = True  # A public checkout is not required to impersonate the owner.
        tag = git("rev-parse", "--verify", TAG + "^{commit}")
        head = git("rev-parse", "--verify", "HEAD")
        foundation = b"86af3b751490b5a4afd859718ad9558295a39611"
        tag_ok = tag.returncode != 0 or (head.returncode == 0
            and tag.stdout.strip() == foundation
            and git("merge-base", "--is-ancestor", TAG + "^{commit}", "HEAD").returncode == 0)
        return branch == b"main" and remote_ok and owner_ok and tag_ok, {
            "release_lifecycle": True, "approved_remote_only": remote_ok,
            "owner_identity_verified_locally": owner_ok if local_available else "not required for public checkout",
            "foundation_tag_pinned_and_ancestor_if_present": tag_ok,
        }

    check("authorized_git_release_state", git_state)

    def template():
        values = env_values(ROOT / ".env.example")
        secret_ok = "REPLACE_USER:REPLACE_PASSWORD" in values["DATABASE_URL"] and values["SESSION_SECRET"] == "REPLACE_WITH_LOCALLY_GENERATED_SECRET"
        portable = all(not re.match(r"^[A-Za-z]:[\\/]|^/", v) for k, v in values.items()
                       if k.endswith("ROOT") or k in ("TEMP", "TMP", "TMPDIR", "HF_HOME", "HF_HUB_CACHE", "TORCH_HOME", "PIP_CACHE_DIR", "NPM_CONFIG_CACHE", "PYTHONPYCACHEPREFIX", "XDG_CACHE_HOME"))
        return secret_ok and portable, {"placeholders_only": secret_ok, "portable_paths": portable}

    check("environment_template_placeholders", template)
    check("line_ending_attributes", lambda: (
        all(b"\r\n" not in (ROOT / p).read_bytes() for p in public)
        and git("check-attr", "text", "eol", "--", "README.md", ".env.example").returncode == 0,
        "UTF-8/LF public files; Git attributes available."))

    def copy_baseline():
        proof = load(audit / "copy_verification.json")
        return proof["verdict"] == "PASS" and proof["copied_files"] == baseline["file_count"] and all(
            x["destination_matches"] and x["source_unchanged"] for x in proof["files"]), "Immutable pristine-copy evidence verified."

    check("relocation_copy_baseline", copy_baseline, private=True)

    def original_workspace():
        source = Path(baseline["source"])
        actual = {p.relative_to(source).as_posix(): digest(p) for p in source.rglob("*") if p.is_file()}
        expected = {x["path"]: x["sha256"] for x in baseline["files"]}
        return actual == expected and all((source / d).is_dir() for d in baseline["directories"]), {"verified_original_files": len(actual)}

    check("original_workspace_unchanged", original_workspace, private=True)

    def integrity():
        result = git("fsck", "--full")
        copy_ok = copy_baseline()[0] if local_available else True
        return result.returncode == 0 and copy_ok, "Current fsck; historical copy proof separate from authorized metadata changes."

    check("git_integrity_and_metadata_preserved", integrity)

    def storage():
        configured = load(audit / "storage_configuration.json")["Paths"]
        local = env_values(ROOT / ".env.local")
        approved = Path(configured["PROJECT_WORKSPACE_ROOT"]).resolve()
        valid = all(Path(v).resolve().is_relative_to(approved) and Path(local[k]).resolve() == Path(v).resolve()
                    for k, v in configured.items())
        return valid and approved == WORKSPACE.resolve() and len(configured) == 19, {"configured_paths": len(configured)}

    check("d_drive_storage_configuration", storage, private=True)
    check("reference_organization_and_paths", lambda: (
        sorted(p.name for p in reference_root.iterdir() if p.is_file()) == sorted(x["filename"] for x in source_inventory)
        and not list(ROOT.glob("*.docx")), "References organized outside public Git history."), private=True)

    def old_paths():
        old = baseline["source"].replace("\\", "/").lower() if baseline else None
        bad = [p for p in public if old and old in (ROOT / p).read_text(encoding="utf-8").replace("\\\\", "\\").replace("\\", "/").lower()]
        return not bad, {"unexpected_public_references": bad, "private_baseline_available": bool(old)}

    check("no_active_old_workspace_references", old_paths)

    def disclosure():
        patterns = [r"\b[A-Za-z]:[\\/]", r"\b\d{9,12}\b", r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----",
                    r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,})\b",
                    r"[\w.+-]+@(?:gmail|outlook|hotmail|yahoo)\.[A-Za-z]+"]
        bad = []
        for relative in public:
            text = (ROOT / relative).read_text(encoding="utf-8")
            if relative == ".env.example":
                # This documented byte budget is a configuration value, not an identifier.
                text = text.replace("FACE_CACHE_MAX_BYTES=" + str(128 * 1024 * 1024),
                                    "FACE_CACHE_MAX_BYTES=<documented-budget>")
            if any(re.search(pattern, text) for pattern in patterns):
                bad.append(relative)
        return not bad, {"scanned_files": len(public), "findings": bad, "manual_staged_review_required": True}

    check("public_disclosure_scan", disclosure)

    def license_check():
        data = (ROOT / "LICENSE").read_bytes()
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        reverse = data.replace(b"Copyright (c) 2026 SabetAbderrahmane", b"Copyright (c) 2026 The Shop", 1)
        clauses = all(x in data for x in [b"1. NOTICE AND FLOW-DOWN.", b"2. NO CLAUDE EXCLUSION AND RESERVATION OF RIGHTS.", b"3. DISCLAIMER."])
        valid = hashlib.sha256(data).hexdigest() == LICENSE_HASH and hashlib.sha256(reverse).hexdigest() == UPSTREAM_HASH
        valid = valid and data.startswith(b"MIT + NO CLAUDE License (MITNC-1.0)\nSPDX-License-Identifier: LicenseRef-MITNC-1.0\n")
        valid = valid and b"MITNC-1.1" not in data and clauses and "MITNC--1.0" in readme and "source-available" in readme
        valid = valid and "c60939f0d38bcd3368c16680de33d2cf96adb87a" in (ROOT / "docs/LICENSE_PROVENANCE.md").read_text()
        return valid, {"identifier": "LicenseRef-MITNC-1.0", "exact_template_except_copyright": valid}

    check("pinned_mitnc_1_0_license", license_check)

    output = {"scope": "Offline Phase 0A static governance only", "checks": results,
              "public_candidate_count": len(public), "public_candidates": public,
              "summary": {state: sum(x["status"] == state for x in results) for state in ("PASS", "FAIL", "SKIP")}}
    if args.output:
        target = args.output.resolve()
        private_output = (ROOT / "docs/evidence").resolve()
        if not target.is_relative_to(private_output):
            parser.error("Output must stay inside ignored docs/evidence")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((json.dumps(output, indent=2) + "\n").encode())
    print(json.dumps({"summary": output["summary"], "public_candidates": len(public),
                      "failures": [x for x in results if x["status"] == "FAIL"]}, indent=2))
    return 1 if output["summary"]["FAIL"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
