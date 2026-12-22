import copy, pytest
from factory_foundations.spec import validate_blueprint, sample_blueprint, BlueprintError
def ok(): return copy.deepcopy(sample_blueprint())
def test_valid(): assert validate_blueprint(ok())["valid"] is True
def test_summary(): assert validate_blueprint(ok())["stages"][0]=="intake"
def test_missing_name():
    s=ok(); s["name"]=""
    with pytest.raises(BlueprintError): validate_blueprint(s)
def test_missing_version():
    s=ok(); del s["version"]
    with pytest.raises(BlueprintError): validate_blueprint(s)
def test_missing_stage():
    s=ok(); s["stages"]=[x for x in s["stages"] if x["name"]!="test"]
    with pytest.raises(BlueprintError,match="test"): validate_blueprint(s)
def test_stage_order():
    s=ok(); s["stages"][0],s["stages"][1]=s["stages"][1],s["stages"][0]
    with pytest.raises(BlueprintError,match="order"): validate_blueprint(s)
def test_duplicate_stage():
    s=ok(); s["stages"].append(dict(s["stages"][0]))
    with pytest.raises(BlueprintError,match="unique"): validate_blueprint(s)
def test_stage_needs_owner():
    s=ok(); s["stages"][0]["owner"]=""
    with pytest.raises(BlueprintError,match="owner"): validate_blueprint(s)
def test_stage_needs_evidence():
    s=ok(); s["stages"][0]["evidence"]=""
    with pytest.raises(BlueprintError,match="evidence"): validate_blueprint(s)
def test_release_needs_human_gate():
    s=ok()
    for x in s["stages"]:
        if x["name"]=="release": x["human_gate"]=False
    with pytest.raises(BlueprintError,match="human_gate"): validate_blueprint(s)
def test_high_risk_custom_stage():
    s=ok(); s["stages"].append({"name":"data_change","owner":"data","evidence":"log","risk":"high"})
    with pytest.raises(BlueprintError): validate_blueprint(s)
def test_wildcard_tools():
    s=ok(); s["agents"][0]["tools"]=["*"]
    with pytest.raises(BlueprintError,match="wildcard"): validate_blueprint(s)
def test_agent_needs_role():
    s=ok(); s["agents"][0]["role"]=""
    with pytest.raises(BlueprintError): validate_blueprint(s)
def test_forbidden_permission():
    s=ok(); s["repositories"][0]["permissions"]=["read","force_push"]
    with pytest.raises(BlueprintError,match="forbidden"): validate_blueprint(s)
def test_unknown_permission():
    s=ok(); s["repositories"][0]["permissions"]=["read","teleport"]
    with pytest.raises(BlueprintError,match="unknown"): validate_blueprint(s)
def test_repo_needs_permissions():
    s=ok(); s["repositories"][0]["permissions"]=[]
    with pytest.raises(BlueprintError): validate_blueprint(s)
def test_gate_threshold_range():
    s=ok(); s["evaluation_gates"][0]["threshold"]=1.5
    with pytest.raises(BlueprintError,match="threshold"): validate_blueprint(s)
def test_not_mapping():
    with pytest.raises(BlueprintError): validate_blueprint(["nope"])
