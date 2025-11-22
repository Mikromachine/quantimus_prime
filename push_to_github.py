import os
from github import Github
from dotenv import load_dotenv
import zipfile
import requests

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")
REPO = "Mikromachine/quantimus_prime"
VERSION_FILE = "version.txt"


def read_version():
    with open(VERSION_FILE, "r") as f:
        return f.read().strip()


def increment_version():
    v = read_version()
    major, minor, patch = map(int, v.split("."))
    patch += 1
    new_v = f"{major}.{minor}.{patch}"
    with open(VERSION_FILE, "w") as f:
        f.write(new_v)
    return new_v


def zip_project():
    zip_name = "quantimus_prime.zip"
    with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk("."):
            for file in files:
                if file.endswith(".pyc") or "__pycache__" in root:
                    continue
                z.write(os.path.join(root, file))
    return zip_name


if __name__ == "__main__":
    new_version = increment_version()
    zip_path = zip_project()

    g = Github(TOKEN)
    repo = g.get_repo(REPO)

    release = repo.create_git_release(
        tag=f"v{new_version}",
        name=f"v{new_version}",
        message="Auto-released by quantimus_prime system."
    )

    release.upload_asset(zip_path)
    print(f"Uploaded v{new_version} successfully.")
