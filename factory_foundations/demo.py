from .spec import validate_blueprint, sample_blueprint
from .gates import EvaluationGate
def main():
    s=validate_blueprint(sample_blueprint())
    print("blueprint valid:",s["valid"])
    print("factory:",s["name"],"version",s["version"])
    print("stages:"," -> ".join(s["stages"]))
    print("agents:",", ".join(s["agents"]))
    print("repositories:",", ".join(s["repositories"]))
    g=EvaluationGate("quality",0.8)
    print("gate pass:",g.evaluate(0.92,evidence="test-report").allowed)
    print("gate reject:",g.evaluate(0.55,evidence="test-report").allowed)
    print("gate bypass refused:",not g.bypass().allowed)
    print("gate no-evidence refused:",not g.evaluate(0.99).allowed)
if __name__=="__main__": main()
