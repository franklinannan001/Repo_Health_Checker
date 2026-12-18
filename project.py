from pathlib import Path
import sys
import re


def main():
    print(f"\n{"~="*20}REPO HEALTH CHECKER{"~="*20}")
    print("-" * 99)
    try:
        repo = get_path(Path(input("Enter the path to the directory: ")))
    except ValueError as e:
        sys.exit(e)
    except KeyboardInterrupt:
        sys.exit("\n>>> See you again soon")

    if validate_git_repo(repo) is not True:
        sys.exit("\n>>> Not a Git repository!")

    if check_readme(repo):
        print(f"\nFileFound: README\n    >>> {readme_length(repo)} lines")
    else:
        print("\nFileMissing: README")

    if check_gitignore(repo):
        print("\nFileFound: .gitignore")
        files = gitignore_files(repo)
        for file in files:
            print(f"    >>> {file}", end="")
    else:
        print("\nFileMissing: .gitignore")

    n = 0
    for file in get_python_files(repo):
        n += 1
        print(f"\nPython File {n}: {file.name}")
        for e in check_akia(file):
            if e is not None:
                print(e)

        for e in check_asia(file):
            if e is not None:
                print(e)

        for e in check_sk_live(file):
            if e is not None:
                print(e)

        for e in check_sk_test(file):
            if e is not None:
                print(e)

        for e in check_ghp(file):
            if e is not None:
                print(e)

        for e in check_gho(file):
            if e is not None:
                print(e)

        for e in check_ghs(file):
            if e is not None:
                print(e)

        for e in check_xoxb(file):
            if e is not None:
                print(e)

        for e in check_xoxp(file):
            if e is not None:
                print(e)

        for e in check_link(file):
            if e is not None:
                print(e)

        for e in check_rsa(file):
            if e is not None:
                print(e)

        for e in check_key(file):
            if e is not None:
                print(e)

        for e in check_connection_strings(file):
            if e is not None:
                print(e)


def get_path(dir_path):
    """Get the path of a directory"""
    if dir_path.is_dir():
        return dir_path
    else:
        raise ValueError("\n>>> Directory path not found!")


def validate_git_repo(p):
    """Check whether the Repo has a .git directory"""
    for file in p.iterdir():
        if re.search(r"\.git$", str(file)):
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


def readme_length(p):
    """Iterate over the lines of the README and return their number"""
    for file in p.iterdir():
        if re.search(r"README(\.md)?$", str(file)):
            with open(file) as f:
                n = 0
                for l in f.readlines():
                    n += 1

                return n


def check_gitignore(p):
    """Look for .gitignore in the repository"""
    for file in p.iterdir():
        if re.search(r"\.gitignore$", str(file)):
            return True
    else:
        return False


def gitignore_files(p):
    """Look inside a .gitignore file and return the names of the files"""
    for file in p.iterdir():
        if re.search(r"\.gitignore$", str(file)):
            with open(file) as f:
                listing = []
                for doc in f:
                    listing.append(doc)

                return listing


def get_python_files(p):
    """Return a list of all paths of python files in our directory"""
    return [
        file for file in p.glob("**/*.py") if file.is_file() and file.suffix == ".py"
    ]


def check_connection_strings(p):
    """Look for code with scheme://username:password@hostname:port/path"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r".+://.+:.+@.+:.+/.+", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: Connection String: 'scheme://username:password@hostname:port/path'"


def check_key(p):
    """Look for code with -----BEGIN PRIVATE KEY-----"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"-----BEGIN PRIVATE KEY-----", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: Private Key: '-----BEGIN PRIVATE KEY-----'"


def check_rsa(p):
    """Look for code with -----BEGIN RSA PRIVATE KEY-----"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"-----BEGIN RSA PRIVATE KEY-----", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: Private Key: '-----BEGIN RSA PRIVATE KEY-----'"


def check_link(p):
    """Look for the link: 'https://hooks.slack.com/services/'"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"https://hooks.slack.com/services/?", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: Webhook: 'https://hooks.slack.com/services/'"


def check_xoxp(p):
    """Look for code with xoxp-"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"xoxp-", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: Slack Token: 'xoxp-'"


def check_xoxb(p):
    """Look for code with xoxb-"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"xoxb-", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: Slack Token: 'xoxb-'"


def check_ghs(p):
    """Look for code beginning with ghs_"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"ghs_.+", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: GitHub Token: 'ghs_'"


def check_gho(p):
    """Look for code beginning with gho_"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"gho_.+", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: GitHub Token: 'gho_'"


def check_ghp(p):
    """Look for code beginning with ghp_"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"ghp_.+", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: GitHub Token: 'ghp_'"


def check_sk_test(p):
    """Look for code beginning with sk_test_"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"sk_test_.+", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: Stripe API Key: 'sk_test_'"


def check_sk_live(p):
    """Look for code beginning with sk_live_"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"sk_live_.+", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: Stripe API Key: 'sk_live_'"


def check_asia(p):
    """Look for code beginning with ASIA"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"ASIA[A-Z0-9]{16}", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: AWS Access Key: 'ASIA'"


def check_akia(p):
    """Look for code beginning with AKIA"""
    with open(p, encoding="utf-8", errors="ignore") as f:
        for n, line in enumerate(f.readlines()):
            if re.search(r"AKIA[A-Z0-9]{16}", line, re.IGNORECASE):
                yield f"    >>> Line {n+1}: AWS Access Key: 'AKIA'"


if __name__ == "__main__":
    main()
