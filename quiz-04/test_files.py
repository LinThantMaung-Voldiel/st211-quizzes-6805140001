def test_create_file(tmp_path):
    test_file = tmp_path / "hello.txt"

    test_file.write_text("Hello, Pytest!")

    assert test_file.exists()
    assert test_file.read_text() == "Hello, Pytest!"

def test_update_file(tmp_path):
    test_file = tmp_path / "notes.txt"

    test_file.write_text("Original content")
    test_file.write_text("Updated content")

    assert test_file.read_text() == "Updated content"