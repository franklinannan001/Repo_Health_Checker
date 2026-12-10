from pathlib import Path


#C:\Users\ADMIN\OneDrive\Desktop\NOCTURNE S1
def main():
    ...


def get_repo():
    """Get the path of a Git Repo"""
    repo_path = Path(input("Enter the path to the repo: "))
    if repo_path.exists():
        return repo_path
    else:
        raise ValueError("Path not found!")


def readme_checker():
    """Check if a Repo has a README"""
    ...


if __name__ == "__main__":
    main()