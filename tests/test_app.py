from app import add, greet, main


def test_greet():
    assert greet("小明") == "你好，小明！欢迎使用 hello-tool。"


def test_add():
    assert add(1, 2) == 3
    assert add(0.5, 0.25) == 0.75


def test_cli_add(capsys):
    assert main(["add", "2", "3"]) == 0
    assert capsys.readouterr().out.strip() == "5"


def test_cli_greet(capsys):
    assert main(["--name", "测试"]) == 0
    assert "测试" in capsys.readouterr().out
