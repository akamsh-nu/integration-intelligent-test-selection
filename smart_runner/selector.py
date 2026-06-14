
def select_tests(workflow_tests, launchable_tests=None, risk_score="LOW"):
    launchable_tests=launchable_tests or []
    selected=set(workflow_tests)
    if risk_score in ["MEDIUM","HIGH"]:
        selected.update(launchable_tests)
    return sorted(selected)
