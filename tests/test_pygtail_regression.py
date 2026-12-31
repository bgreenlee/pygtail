from pygtail.core import Pygtail


def test_paths_resume_without_replaying_old_lines(tmp_path):
    log = tmp_path / "app.log"
    state = tmp_path / "position"
    log.write_text("one\n")
    assert Pygtail(log, offset_file=state).readlines() == ["one\n"]
    with log.open("a") as out:
        out.write("two\n")
    assert Pygtail(log, offset_file=state).readlines() == ["two\n"]
