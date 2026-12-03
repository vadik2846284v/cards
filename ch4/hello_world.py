def hello():
    with open("hello.txt", "w") as f:
        f.write("Hello World!\n")


if __name__ == "__main__":
    hello()

def test_hello():
    file_name = "hello.txt"
    hello()
    with open(file_name, "r") as f:
        file_input = f.read()
        assert file_input == "Hello World!\n"

def test_hello_with_fixture(tmp_path, monkeypatch):
    file_name = "hello.txt"
    monkeypatch.chdir(tmp_path)
    print(f"Creating file {file_name} on path {tmp_path}/{file_name}")
    hello()
    with open(file_name, "r") as f:
        file_input = f.read()
        assert file_input == "Hello World!\n"

