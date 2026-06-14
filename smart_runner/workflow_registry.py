
import json

class WorkflowRegistry:
    def __init__(self, mapping_file="workflow_mapping.json"):
        with open(mapping_file) as f:
            self.mapping=json.load(f)

    def get_workflows(self, changed_files):
        workflows=[]
        for wf,cfg in self.mapping.items():
            if any(f in cfg.get("files",[]) for f in changed_files):
                workflows.append(wf)
        return workflows

    def get_tests(self, workflows):
        tests=[]
        for wf in workflows:
            tests.extend(self.mapping.get(wf,{}).get("tests",[]))
        return sorted(set(tests))
