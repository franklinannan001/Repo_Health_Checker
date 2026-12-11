from pathlib import Path
import sys
import re


#C:\Users\ADMIN\OneDrive\Desktop\NOCTURNE S1
def main():
    try:
        repo = get_path()
    except ValueError as e:
        sys.exit(e)

    print(validate_git_repo(repo))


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