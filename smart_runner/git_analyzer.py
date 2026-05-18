import subprocess

def get_changed_files(base_branch="main"):
    """
    Returns a list of files changed between the current branch and the base branch.
    For local testing, we can just look at unstaged/staged changes, but in CI it's usually between branches.
    """
    try:
        # For simplicity in POC, let's just use `git status --porcelain` to get locally modified files
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True, text=True, check=True
        )
        changed_files = []
        for line in result.stdout.splitlines():
            if line:
                # porcelain format is always 2 chars status, 1 space, path
                filepath = line[3:].strip()
                changed_files.append(filepath)
        return changed_files
    except subprocess.CalledProcessError as e:
        print(f"Error getting git changes: {e}")
        return []
