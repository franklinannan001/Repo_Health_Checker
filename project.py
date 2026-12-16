from pathlib import Path
import sys
import re


def main():
    try:
        repo = get_path()
    except ValueError as e:
        sys.exit(e)

    if validate_git_repo(repo) is not True:
        sys.exit("Not a Git repository!")

    if check_readme(repo):
        print(f"README found: {readme_length(repo)} lines")
    else:
        print("README not found!")

    if check_gitignore(repo):
        print(".gitignore found")
        files = gitignore_files(repo)
        for file in files:
            print(f">>>{file}", end="")
    else:
        print(".gitignore not found!")


def gitignore_files(p):
    """Look inside a .gitignore file and return the names of the files"""
    for file in p.iterdir():
        if re.search(r"\.gitignore$", str(file)):
            with open(file) as f:
                listing = []
                for doc in f:
                    listing.append(doc)

                return listing


def check_gitignore(p):
    """Look for .gitignore in the repository"""
    for file in p.iterdir():
        if re.search(r"\.gitignore$", str(file)):
            return True
    else:
        return False


def readme_length(p):
    """Iterate over the lines of the README and return their number"""
    for file in p.iterdir():
        if re.search(r"README(\.md)?$", str(file)):
            with open(file) as f:
                n = 0
                for l in f.readlines():
                    n+=1

                return n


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
        raise ValueError("Directory path not found!")


if __name__ == "__main__":
    main()
