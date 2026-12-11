from pathlib import Path
import sys
import re


#C:\Users\ADMIN\OneDrive\Desktop\NOCTURNE S1
def main():
    try:
        repo = get_path()
    except ValueError as e:
        sys.exit(e)

    if validate_git_repo(repo) is not True:
        sys.exit("Not a Git repository!")

    if check_readme(repo):
        print("README found")
    else:
        print("README not found!")

    if check_gitignore(repo):
        print(".gitgnore found")
    else:
        print(".gitignore not found!")


def check_gitignore(p):
    """Look for .gitignore in the repository"""
    for file in p.iterdir():
        if re.search(r"\.gitignore$", str(file)):
            return True
    else:
        return False


def check_readme(p):
    """Scan the repository and look for a README"""
    for file in p.iterdir():
        if re.search(r"README(\.md)?$", str(file)):
            return True
    else:
        return False


def validate_git_repo(p):
    """Check whether the Repo has a .git directory"""
    for file in p.iterdir():
        if re.search(r"\.git$", str(file)):
            return True
    else:
        return False


def get_path():
    """Get the path of a directory"""
    dir_path = Path(input("Enter the path to the directory: "))
    if dir_path.is_dir():
        return dir_path
    else:
        raise ValueError("Path not found!")


if __name__ == "__main__":
    main()