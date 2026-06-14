import os
import httpx
import logging

logger = logging.getLogger(__name__)

class LaunchableService:
    """
    Service layer for interacting with Launchable's API.
    Handles recording builds, commits, test results, and requesting smart test recommendations.
    """
    
    def __init__(self, workspace: str = None):
        self.api_url = "https://api.mercury.launchableinc.com"
        self.token = os.environ.get("LAUNCHABLE_TOKEN")
        self.workspace = workspace or os.environ.get("LAUNCHABLE_WORKSPACE", "default")
        
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }
        
    async def record_build(self, build_name: str):
        """
        Equivalent to: launchable record build --name <build_name>
        Creates a new build context in Launchable.
        """
        if not self.token:
            logger.warning("LAUNCHABLE_TOKEN not set. Skipping record_build.")
            return False
            
        endpoint = f"{self.api_url}/intake/workspaces/{self.workspace}/builds"
        payload = {
            "buildNumber": build_name
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(endpoint, headers=self.headers, json=payload)
                response.raise_for_status()
                logger.info(f"Successfully recorded build {build_name} to Launchable.")
                return True
        except httpx.HTTPError as e:
            logger.error(f"Failed to record build to Launchable: {e}")
            return False

    async def record_commit(self, build_name: str = None):
        """
        Equivalent to: launchable record commit
        Note: Current Launchable version does NOT accept 'launchable record commit .'
        """
        import subprocess
        
        b_name = build_name or os.environ.get("LAUNCHABLE_BUILD_NAME")
        if not b_name:
            logger.error("No build name provided for record_commit.")
            return False
            
        # We explicitly omit the '.' at the end based on your note
        cmd = ["launchable", "record", "commit", "--build", b_name]
        
        try:
            process = subprocess.run(cmd, capture_output=True, text=True, check=True)
            logger.info(f"Successfully recorded commits to Launchable for build {b_name}.")
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to record commits via Launchable CLI: {e.stderr}")
            return False
        except FileNotFoundError:
            logger.error("Launchable CLI not found. Please ensure 'launchable' is installed and in PATH.")
            return False

    async def get_recommended_tests(self, target: str = "30%", build_name: str = None):
        """
        Equivalent to: launchable subset --target <target>
        Requests test recommendations for the given build.
        Returns a list of recommended test paths.
        """
        import subprocess
        
        b_name = build_name or os.environ.get("LAUNCHABLE_BUILD_NAME")
        if not b_name:
            logger.error("No build name provided for get_recommended_tests.")
            return []
            
        cmd = ["launchable", "subset", "--build", b_name, "--target", target, "pytest", "tests/"]
        
        try:
            process = subprocess.run(cmd, capture_output=True, text=True, check=True)
            # launchable subset outputs the selected test paths to stdout, one per line
            output_lines = process.stdout.strip().splitlines()
            tests = [line.strip() for line in output_lines if line.strip()]
            logger.info(f"Successfully retrieved {len(tests)} recommended tests from Launchable.")
            return tests
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to get Launchable recommendations via CLI: {e.stderr}")
            return []
        except FileNotFoundError:
            logger.error("Launchable CLI not found. Please ensure 'launchable' is installed and in PATH.")
            return []

    async def record_tests(self, report_file: str, build_name: str = None):
        """
        Equivalent to: launchable record tests <report_file>
        Uploads the test report to Launchable to train the historical ML model.
        """
        import subprocess
        
        b_name = build_name or os.environ.get("LAUNCHABLE_BUILD_NAME")
        if not b_name:
            logger.error("No build name provided for record_tests.")
            return False
            
        if not os.path.exists(report_file):
            logger.error(f"Test report file not found at {report_file}")
            return False
            
        cmd = ["launchable", "record", "tests", "--build", b_name, "pytest", report_file]
        
        try:
            process = subprocess.run(cmd, capture_output=True, text=True, check=True)
            logger.info(f"Successfully recorded test results from {report_file} to Launchable.")
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to record tests via Launchable CLI: {e.stderr}")
            return False
        except FileNotFoundError:
            logger.error("Launchable CLI not found. Please ensure 'launchable' is installed and in PATH.")
            return False
