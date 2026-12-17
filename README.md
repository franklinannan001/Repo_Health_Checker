# Repo Health Checker

#### Video Demo: <URL HERE>

#### Description:

**Repo Health Checker** is a Python command-line utility designed to audit local Git repositories for essential documentation, ignore configurations, and accidentally exposed secrets or API credentials. Built with Python's standard library (`pathlib`, `re`, and `sys`), the tool provides developers with a fast, automated pre-commit or repository-wide security and structure check without exposing sensitive values in full.

---

## Features

* **Repository Validation:** Verifies that the target directory exists and is a valid Git repository by checking for the presence of a hidden `.git` directory.
* **Documentation & Hygiene Checks:**
  * Scans the root directory for a `README` or `README.md` file and reports its total line count.
  * Checks for a `.gitignore` file and lists all ignored file patterns configured inside it.
* **Recursive Secret Scanning:** Recursively scans all `.py` files within the repository (`**/*.py`) line-by-line using regular expressions to flag potential credential leaks while redacting the actual secret values.
* **Safe Reporting:** Reports the general type of secret prefix or pattern detected alongside its exact file name and line number, ensuring raw secrets are never printed to the terminal.

---

## Supported Secret Patterns

The scanner inspects Python source files for the following credential prefixes, headers, and connection string formats:

| Category | Pattern / Prefix Detected |
| :--- | :--- |
| **AWS Access Keys** | `AKIA...`, `ASIA...` |
| **Stripe API Keys** | `sk_live_...`, `sk_test_...` |
| **GitHub Tokens** | `ghp_...`, `gho_...`, `ghs_...` |
| **Slack Tokens & Webhooks** | `xoxb-`, `xoxp-`, `https://slack.com` |
| **Private Keys** | `-----BEGIN RSA PRIVATE KEY-----`, `-----BEGIN PRIVATE KEY-----` |
| **Connection Strings** | `scheme://username:password@hostname:port/path` |

---

## Project Structure

* **`project.py`**: Contains the `main()` entry point and modular top-level functions for path validation (`get_path`, `validate_git_repo`), repository hygiene checks (`check_readme`, `readme_length`, `check_gitignore`, `gitignore_files`), file discovery (`get_python_files`), and pattern-specific secret scanners (`check_akia`, `check_sk_live`, `check_ghp`, etc.).
* **`test_project.py`**: Comprehensive unit test suite built with `pytest`. Utilizes `pytest`'s `tmp_path` fixture to create isolated, temporary mock repositories in memory/disk, ensuring all file-checking and regex-matching functions are thoroughly verified without touching real repositories.
* **`requirements.txt`**: Lists third-party dependencies required to run the test suite.

---

## Installation & Usage

1. **Clone the repository and install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the health checker:**
   ```bash
   python project.py
   ```

3. **Enter a repository path when prompted:**
   ```text
   ~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=REPO HEALTH CHECKER~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=
   ---------------------------------------------------------------------------------------------------
   Enter the path to the directory: /path/to/your/repo
   ```
   *If the path does not exist or lacks a `.git` folder, the program safely exits with a clear notification.*

4. **Run the test suite:**
   ```bash
   pytest test_project.py
   ```
