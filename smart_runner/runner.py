import sys
import subprocess
import os
from smart_runner.git_analyzer import get_changed_files
from smart_runner.selector_rules import select_tests_for_changes

def main():
    print("=== Intelligent API Regression Testing System ===")
    
    changed_files = get_changed_files()
    if not changed_files:
        print("No changed files detected. Running default minimal suite (smoke tests).")
        sys.exit(subprocess.run([sys.executable, "-m", "pytest", "-m", "smoke"]).returncode)

    print(f"Detected changed files: {changed_files}")
    
    selected_tests = select_tests_for_changes(changed_files)
    
    if not selected_tests:
        print("Changed files do not map to any specific tests. Running full regression suite.")
        sys.exit(subprocess.run([sys.executable, "-m", "pytest", "-m", "regression"]).returncode)
    
    print(f"Selected impacted API URLs: {selected_tests}")
    
    # Execute selected tests for impacted URLs
    cmd = [sys.executable, "-m", "pytest", "--junitxml=api_test_report.xml"]
    for url in selected_tests:
        cmd.extend(["--api-url", url])
        
    print(f"Executing: {' '.join(cmd)}")
    
    result = subprocess.run(cmd)
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()
