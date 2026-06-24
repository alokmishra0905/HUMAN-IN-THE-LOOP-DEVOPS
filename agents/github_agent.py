import os
from github import Github

GITHUB_TOKEN = os.environ["GITHUB_TOKEN"]

g = Github(GITHUB_TOKEN)

def get_repo_readme(repo_name):

    repo = g.get_repo(repo_name)

    file = repo.get_contents("README.md")

    content = file.decoded_content.decode()

    return content