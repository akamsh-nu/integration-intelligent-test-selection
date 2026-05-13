import json

def select_tests_for_changes(changed_files, mapping_file="smart_runner/mapping.json"):
    """
    Reads the mapping file and returns a unique set of tests to run based on changed files.
    """
    try:
        with open(mapping_file, "r") as f:
            mapping = json.load(f)
    except FileNotFoundError:
        print(f"Mapping file {mapping_file} not found.")
        return []

    selected_tests = set()
    for changed_file in changed_files:
        # Normalize path separators for Windows
        changed_file = changed_file.replace("\\", "/")
        if changed_file in mapping:
            tests = mapping[changed_file]
            selected_tests.update(tests)
    
    return list(selected_tests)
