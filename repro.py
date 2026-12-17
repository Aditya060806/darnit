import os, subprocess, tempfile

for var in ("XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_STATE_HOME", "XDG_CACHE_HOME"):
    os.environ[var] = tempfile.mkdtemp()
from darnit.core.utils import RecordedGhApi, set_gh_api_responder
set_gh_api_responder(RecordedGhApi({}))

repo = tempfile.mkdtemp()
def git(*args):
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
git("init", "-q", "-b", "main")
git("config", "user.email", "t@example.com"); git("config", "user.name", "t")
git("remote", "add", "origin", "https://github.com/acme/widget.git")
open(os.path.join(repo, "README.md"), "w").write("# widget\n")
git("add", "-A"); git("commit", "-q", "-m", "init")

from darnit_baseline.remediation.orchestrator import run_remediation
report = run_remediation(local_path=repo, owner="acme", repo="widget", dry_run=False)
print("OSPS-VM-02.01:", [o.kind for o in report.run.outcomes if o.control_id == "OSPS-VM-02.01"])
print("SECURITY.md exists:", os.path.exists(os.path.join(repo, "SECURITY.md")))
print("SUPPORT.md exists:", os.path.exists(os.path.join(repo, "SUPPORT.md")))
print([l.strip() for l in open(os.path.join(repo, "SUPPORT.md")) if "SECURITY.md" in l])
