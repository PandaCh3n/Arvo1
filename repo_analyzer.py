import os
import tempfile
from git import Repo

def analyze_repo(repo_url):
    temp_dir = tempfile.mkdtemp()
    result = {
        "path": temp_dir,
        "has_requirements": False,
        "has_package_json": False,
        "framework": "unknown"
    }

    try:
        Repo.clone_from(repo_url, temp_dir)
    except:
        return {"error": "Failed to clone repository."}
    
    # Recursive search for all directories
    for root, dirs, files in os.walk(temp_dir):
        if "requirements.txt" in files:
            result["has_requirements"] = True
            try:
                with open(os.path.join(root, "requirements.txt"), "r") as f:
                    content = f.read().lower()
                    if "flask" in content:
                        result["framework"] = "flask"
                    elif "django" in content:
                        result["framework"] = "django"
            except:
                pass

        if "package.json" in files:
            result["has_package_json"] = True
            result["framework"] = "nodejs"

    return result
