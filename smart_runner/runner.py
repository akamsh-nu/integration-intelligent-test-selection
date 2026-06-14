
import subprocess,sys
from smart_runner.git_analyzer import get_changed_files
from smart_runner.llm_analyzer import analyze_impact_with_llm
from smart_runner.workflow_registry import WorkflowRegistry
from smart_runner.reviewbot_adapter import ReviewBot
from smart_runner.selector import select_tests

def main():
    changed_files=get_changed_files()
    registry=WorkflowRegistry()
    mapped=registry.get_workflows(changed_files)
    llm=[]
    # llm=analyze_impact_with_llm(changed_files) if changed_files else []
    workflows=list(set(mapped+llm))
    workflow_tests=registry.get_tests(workflows)

    risk=ReviewBot().get_risk_score(changed_files)
    final_tests=select_tests(workflow_tests, [], risk)

    cmd=[sys.executable,"-m","pytest"]
    if final_tests:
        cmd.extend(final_tests)
    cmd.append("--junitxml=pytest-report.xml")
    subprocess.run(cmd)

if __name__=="__main__":
    main()
