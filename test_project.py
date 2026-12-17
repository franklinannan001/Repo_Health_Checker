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
    file.write_text("scheme://username:password@hostname:port/path", encoding="utf-8")
    for e in check_connection_strings(file):
        assert (
            e
            == "    >>> Line 1: Found the connection string 'scheme://username:password@hostname:port/path'"
        )


def test_check_key(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("-----BEGIN PRIVATE KEY-----", encoding="utf-8")
    for e in check_key(file):
        assert e == "    >>> Line 1: Found the prefix '-----BEGIN PRIVATE KEY-----'"


def test_check_rsa(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("-----BEGIN RSA PRIVATE KEY-----", encoding="utf-8")
    for e in check_rsa(file):
        assert e == "    >>> Line 1: Found the prefix '-----BEGIN RSA PRIVATE KEY-----'"


def test_check_link(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("https://hooks.slack.com/services/", encoding="utf-8")
    for e in check_link(file):
        assert (
            e == "    >>> Line 1: Found the link: 'https://hooks.slack.com/services/'"
        )


def test_check_xoxp(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("xoxp-", encoding="utf-8")
    for e in check_xoxp(file):
        assert e == "    >>> Line 1: Found the prefix 'xoxp-'"


def test_check_xoxb(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("xoxb-", encoding="utf-8")
    for e in check_xoxb(file):
        assert e == "    >>> Line 1: Found the prefix 'xoxb-'"


def test_check_ghs(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("ghs_", encoding="utf-8")
    for e in check_ghs(file):
        assert e == "    >>> Line 1: Found the prefix 'ghs_'"


def test_check_gho(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("gho_", encoding="utf-8")
    for e in check_gho(file):
        assert e == "    >>> Line 1: Found the prefix 'gho_'"


def test_check_ghp(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("ghp_", encoding="utf-8")
    for e in check_ghp(file):
        assert e == "    >>> Line 1: Found the prefix 'ghp_'"


def test_check_sk_test(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("sk_test_", encoding="utf-8")
    for e in check_sk_test(file):
        assert e == "    >>> Line 1: Found the prefix 'sk_test_'"


def test_check_sk_live(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("sk_live_", encoding="utf-8")
    for e in check_sk_live(file):
        assert e == "    >>> Line 1: Found the prefix 'sk_live_'"


def test_check_asia(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("ASIA", encoding="utf-8")
    for e in check_asia(file):
        assert e == "    >>> Line 1: Found the prefix 'ASIA'"


def test_check_akia(tmp_path):
    d = tmp_path / "repo"
    d.mkdir()
    file = d / "file.py"
    file.write_text("AKIA", encoding="utf-8")
    for e in check_akia(file):
        assert e == "    >>> Line 1: Found the prefix 'AKIA'"
