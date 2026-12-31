from pathlib import Path
from streamlit.testing.v1 import AppTest

def test_journey(entry="app.py"):
    a = AppTest.from_file(str(Path(__file__).resolve().parent / entry), default_timeout=15).run()
    assert not a.exception
    for pid, item in [("101", "headphones"), ("102", "speaker")]:
        a.radio[0].set_value(pid).run()
        for i in range(1,10):
            a.button(key="next").click().run()
            assert not a.exception and a.session_state["step"] == i
            if i == 2:
                assert pid not in a.code[-1].value
            if i == 6:
                assert "id="+pid in a.code[-1].value
        assert item in a.success[0].value
        a.button(key="back").click().run()
        assert "200 OK" in a.code[-1].value
        a.button(key="reset").click().run()
        a.button(key="play").click().run()
        assert a.session_state["playing"]
        a.session_state["last"] = -10
        a.run()
        assert a.session_state["step"] == 2
        a.button(key="play").click().run()
        assert not a.session_state["playing"]
        a.button(key="reset").click().run()
        assert not a.exception and a.session_state["step"] == 0


def test_other_days():
    base = Path(__file__).resolve().parent
    a = AppTest.from_file(str(base / "day02/app.py"), default_timeout=15).run()
    assert not a.exception
    a.select_slider[0].set_value("TCP").run()
    a.radio[0].set_value("TCP").run()
    assert a.success and not a.exception
    b = AppTest.from_file(str(base / "day03/app.py"), default_timeout=15).run()
    assert not b.exception
    b.radio[0].set_value("HTTPS").run()
    assert "encrypted" in b.code[-1].value and not b.exception


if __name__ == "__main__":
    test_journey()
    test_journey("day01/app.py")
    test_other_days()
    print("All three days and the Day 1 launcher passed")
