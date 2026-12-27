import os
import tempfile

import main


def test_line_within_limit():
    assert len(main.LINE) == 88
    assert len(main.LINE) <= 160


def test_single_line():
    assert "\n" not in main.LINE
    assert main.LINE.strip() == main.LINE


def test_late_reply_excuse():
    low = main.LINE.lower()
    assert low.startswith("i replied instantly in my head;")
    assert "thumbs were never cc'd" in low
    assert "http" not in low and "@" not in low


def test_write_entry():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        try:
            path = main.write_entry(main.LINE)
            assert path == os.path.join(tmp, "entry.txt")
            with open(path, encoding="utf-8") as fh:
                assert fh.read() == main.LINE + "\n"
        finally:
            del os.environ["MAKEFUN_OUTPUT_DIR"]


if __name__ == "__main__":
    test_line_within_limit()
    test_single_line()
    test_late_reply_excuse()
    test_write_entry()
    print("all tests passed")
