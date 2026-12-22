"""Validate a software factory blueprint (open factory spec)."""
REQUIRED_STAGES=["intake","plan","build","test","review","release"]
HIGH_RISK={"merge","deploy","release","data_change"}
ALLOWED_PERMISSIONS={"read","write_branch","open_pr","comment"}
FORBIDDEN_PERMISSIONS={"admin","force_push","delete_branch","direct_merge_main"}
class BlueprintError(ValueError): pass
def _require(cond,msg):
    if not cond: raise BlueprintError(msg)
def validate_blueprint(spec):
    _require(isinstance(spec,dict),"spec must be a mapping")
    _require(bool(str(spec.get("name","")).strip()),"name is required")
    _require(bool(str(spec.get("version","")).strip()),"version is required")
    stages=spec.get("stages")
    _require(isinstance(stages,list) and stages,"stages must be a non-empty list")
    names=[s.get("name") for s in stages if isinstance(s,dict)]
    _require(len(names)==len(stages),"every stage must be a mapping with a name")
    _require(len(names)==len(set(names)),"stage names must be unique")
    for req in REQUIRED_STAGES:
        _require(req in names,f"required stage missing: {req}")
    idx=[names.index(r) for r in REQUIRED_STAGES]
    _require(idx==sorted(idx),"required stages must appear in order")
    for s in stages:
        _require(bool(str(s.get("owner","")).strip()),f"stage {s['name']} needs an owner")
        _require(bool(str(s.get("evidence","")).strip()),f"stage {s['name']} needs evidence output")
        if s["name"] in HIGH_RISK or s.get("risk")=="high":
            _require(s.get("human_gate") is True,f"high-risk stage {s['name']} needs human_gate: true")
    agents=spec.get("agents")
    _require(isinstance(agents,list) and agents,"agents must be a non-empty list")
    for a in agents:
        _require(bool(str(a.get("role","")).strip()),"every agent needs a role")
        tools=a.get("tools")
        _require(isinstance(tools,list) and tools,f"agent {a.get('role')} needs tools")
        _require("*" not in tools,f"agent {a['role']} must not use wildcard tools")
    repos=spec.get("repositories")
    _require(isinstance(repos,list) and repos,"repositories must be a non-empty list")
    for r in repos:
        _require(bool(str(r.get("name","")).strip()),"every repository needs a name")
        perms=set(r.get("permissions") or [])
        _require(bool(perms),f"repository {r['name']} needs explicit permissions")
        bad=perms & FORBIDDEN_PERMISSIONS
        _require(not bad,f"repository {r['name']} has forbidden permissions: {sorted(bad)}")
        unknown=perms-ALLOWED_PERMISSIONS
        _require(not unknown,f"repository {r['name']} has unknown permissions: {sorted(unknown)}")
    gates=spec.get("evaluation_gates")
    _require(isinstance(gates,list) and gates,"evaluation_gates must be a non-empty list")
    for g in gates:
        _require(bool(str(g.get("name","")).strip()),"every evaluation gate needs a name")
        t=g.get("threshold")
        _require(isinstance(t,(int,float)) and 0<=t<=1,f"gate {g['name']} threshold must be 0..1")
    return {"name":spec["name"],"version":spec["version"],"stages":names,
            "agents":[a["role"] for a in agents],"repositories":[r["name"] for r in repos],
            "gates":[g["name"] for g in gates],"valid":True}
def sample_blueprint():
    return {"name":"northharvest-factory","version":"1.0",
      "stages":[{"name":n,"owner":"platform-team","evidence":n+"-report","human_gate": n in ("review","release")} for n in REQUIRED_STAGES],
      "agents":[{"role":"planner","tools":["read_issue","read_repo"]},{"role":"builder","tools":["write_branch","run_tests"]},{"role":"reviewer","tools":["read_diff","comment"]}],
      "repositories":[{"name":"northharvest-orders","permissions":["read","write_branch","open_pr"]}],
      "evaluation_gates":[{"name":"quality","threshold":0.8},{"name":"safety","threshold":0.9}]}
