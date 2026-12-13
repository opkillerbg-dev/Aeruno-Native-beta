#!/usr/bin/env python3
"""Audit workflow permissions, immutable action pins and untrusted-code boundaries."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
import yaml

SHA = re.compile(r"^[0-9a-f]{40}$")
WRITE = {"write", "read-write"}

def _perm_map(value):
    return value if isinstance(value, dict) else {}

def audit_workflow(workflow: dict, source: str = "workflow.yml") -> list[str]:
    errors=[]
    if workflow.get("permissions") != {}:
        errors.append(f"{source}: top-level permissions must be an empty mapping")
    raw=json.dumps(workflow,ensure_ascii=False)
    if "pull_request_target" in raw:
        errors.append(f"{source}: pull_request_target is prohibited")
    jobs=workflow.get("jobs")
    if not isinstance(jobs,dict) or not jobs:
        errors.append(f"{source}: jobs mapping is missing or empty"); return errors
    for job_id,job in jobs.items():
        label=f"{source}: job {job_id}"
        if not isinstance(job,dict):
            errors.append(f"{label}: job definition must be a mapping"); continue
        if "permissions" not in job or not isinstance(job.get("permissions"),dict):
            errors.append(f"{label}: explicit per-job permissions mapping is required")
        perms=_perm_map(job.get("permissions"))
        runs=job.get("runs-on")
        if runs == "self-hosted" or (isinstance(runs,list) and any("self-hosted" in str(x) for x in runs)):
            errors.append(f"{label}: self-hosted runners are prohibited")
        if "pull_request_target" in str(job.get("if","")):
            errors.append(f"{label}: pull_request_target condition is prohibited")
        steps=job.get("steps",[])
        job_json=json.dumps(job,ensure_ascii=False)
        zip_derived = (job_id.casefold() in {"preflight","candidate"} or
                       "zone 1" in str(job.get("name"," ")).casefold() or
                       bool(re.search(r"working-directory[^\n]*candidate",job_json,re.I)))
        if zip_derived:
            for k,v in perms.items():
                if str(v).casefold() in WRITE:
                    errors.append(f"{label}: ZIP-derived code cannot receive {k}: {v}")
            if re.search(r"\$\{\{\s*secrets\.",job_json,re.I):
                errors.append(f"{label}: ZIP-derived job references a secret")
        if not isinstance(steps,list):
            errors.append(f"{label}: steps must be a list"); continue
        for i,step in enumerate(steps):
            if not isinstance(step,dict): continue
            uses=step.get("uses")
            if isinstance(uses,str):
                if "@" not in uses or not SHA.fullmatch(uses.rsplit("@",1)[1].split()[0]):
                    errors.append(f"{label}: action is not pinned to a full 40-character commit SHA: {uses}")
                if uses.startswith("actions/checkout@"):
                    persisted=(step.get("with") or {}).get("persist-credentials")
                    if persisted is not False:
                        errors.append(f"{label}: checkout step {i+1} must set persist-credentials: false")
            if re.search(r"\$\{\{\s*secrets\.",json.dumps(step),re.I) and zip_derived:
                errors.append(f"{label}: step {i+1} exposes a secret to ZIP-derived code")
    return errors

def audit_directory(workflows: Path) -> list[str]:
    errors=[]
    for path in sorted(list(workflows.glob("*.yml"))+list(workflows.glob("*.yaml"))):
        try:
            data=yaml.safe_load(path.read_text(encoding="utf-8"))
            if not isinstance(data,dict): raise ValueError("root must be a YAML mapping")
            errors.extend(audit_workflow(data,path.relative_to(workflows.parent.parent).as_posix()))
        except Exception as e:
            errors.append(f"{path}: cannot parse YAML: {type(e).__name__}: {e}")
    return errors

def main() -> int:
    ap=argparse.ArgumentParser(); ap.add_argument("--root",default="."); args=ap.parse_args()
    root=Path(args.root).resolve(); errors=audit_directory(root/".github/workflows")
    if errors:
        print("job-permissions-check: FAIL"); print("\n".join("- "+x for x in errors)); return 1
    print("job-permissions-check: PASS — workflow permissions, actions and trust-zone boundaries verified.")
    return 0
if __name__=="__main__": raise SystemExit(main())
