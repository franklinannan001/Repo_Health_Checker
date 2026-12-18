from project import (
    get_path,
    validate_git_repo,
    check_readme,
    readme_length,
    check_gitignore,
    gitignore_files,
    get_python_files,
    check_connection_strings,
    check_key,
    check_rsa,
    check_link,
    check_xoxp,
    check_xoxb,
    check_ghs,
    check_gho,
    check_ghp,
    check_sk_test,
    check_sk_live,
    check_asia,
    check_akia,
)


def test_get_path(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    assert get_path(d) == d


def test_validate_git_repo(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    git = d / ".git"
    git.mkdir()
    assert validate_git_repo(d) == True


def test_check_readme(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    readme = d / "README"
    readme.write_text("This is a README", encoding="utf-8")
    assert check_readme(d) == True


def test_readme_length(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    readme = d / "README"
    readme.write_text("This is a README", encoding="utf-8")
    assert readme_length(d) == 1


def test_check_gitignore(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    gitignore = d / ".gitignore"
    gitignore.write_text(".env", encoding="utf-8")
    assert check_gitignore(d) == True


def test_gitignore_files(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    gitignore = d / ".gitignore"
    gitignore.write_text(".env", encoding="utf-8")
    assert gitignore_files(d) == [".env"]


def test_get_python_files(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("print('Hello, world')", encoding="utf-8")
    assert get_python_files(d) == [file]


def test_check_connection_strings(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("postgres://admin:1234@db.example.com:5432/app", encoding="utf-8")
    patterns = []
    for e in check_connection_strings(file):
        patterns.append(e)

    assert "    >>> Line 1: Connection String: 'scheme://username:password@hostname:port/path'" in patterns

def test_check_key(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("-----BEGIN PRIVATE KEY-----", encoding="utf-8")
    patterns = []
    for e in check_key(file):
        patterns.append(e)
    
    assert "    >>> Line 1: Private Key: '-----BEGIN PRIVATE KEY-----'" in patterns


def test_check_rsa(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("-----BEGIN RSA PRIVATE KEY-----", encoding="utf-8")
    patterns = []
    for e in check_rsa(file):
        patterns.append(e)
    
    assert "    >>> Line 1: Private Key: '-----BEGIN RSA PRIVATE KEY-----'" in patterns


def test_check_link(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("https://hooks.slack.com/services/", encoding="utf-8")
    patterns = []
    for e in check_link(file):
        patterns.append(e)
    
    assert "    >>> Line 1: Webhook: 'https://hooks.slack.com/services/'" in patterns


def test_check_xoxp(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("xoxp-", encoding="utf-8")
    patterns = []
    for e in check_xoxp(file):
        patterns.append(e)
        
    assert "    >>> Line 1: Slack Token: 'xoxp-'" in patterns


def test_check_xoxb(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("xoxb-", encoding="utf-8")
    patterns = []
    for e in check_xoxb(file):
        patterns.append(e)
        
    assert "    >>> Line 1: Slack Token: 'xoxb-'" in patterns


def test_check_ghs(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("ghs_AbCdEfGhIjKlMnOpQrStUvWxYz0123456789", encoding="utf-8")
    patterns = []
    for e in check_ghs(file):
        patterns.append(e)
        
    assert "    >>> Line 1: GitHub Token: 'ghs_'" in patterns


def test_check_gho(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("gho_1a2B3c4D5e6F7g8H9i0Jk2L3m4N5o6P7q8R", encoding="utf-8")
    patterns = []
    for e in check_gho(file):
        patterns.append(e)
        
    assert "    >>> Line 1: GitHub Token: 'gho_'" in patterns


def test_check_ghp(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("ghp_0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZab", encoding="utf-8")
    patterns = []
    for e in check_ghp(file):
        patterns.append(e)
        
    assert "    >>> Line 1: GitHub Token: 'ghp_'" in patterns


def test_check_sk_test(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("sk_test_example_placeholder_do_not_use_0000", encoding="utf-8")
    patterns = []
    for e in check_sk_test(file):
        patterns.append(e)
        
    assert "    >>> Line 1: Stripe API Key: 'sk_test_'" in patterns


def test_check_sk_live(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("sk_live_example_placeholder_do_not_use_0000", encoding="utf-8")
    patterns = []
    for e in check_sk_live(file):
        patterns.append(e)
        
    assert e == "    >>> Line 1: Stripe API Key: 'sk_live_'"


def test_check_asia(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("ASIAJEXAMPLEXEG2JICEA", encoding="utf-8")
    patterns = []
    for e in check_asia(file):
        patterns.append(e)
        
    assert "    >>> Line 1: AWS Access Key: 'ASIA'" in patterns


def test_check_akia(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("AKIAIOSFODNN7EXAMPLE", encoding="utf-8")
    patterns = []
    for e in check_akia(file):
        patterns.append(e)
        
    assert "    >>> Line 1: AWS Access Key: 'AKIA'" in patterns
