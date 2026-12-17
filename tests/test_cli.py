import io

from perfectclone.cli import Progress


class Stream(io.StringIO):
    def __init__(self, tty):
        super().__init__()
        self.tty = tty

    def isatty(self):
        return self.tty


def test_progress_off_a_terminal_prints_at_most_a_line_every_5_seconds():
    times = iter([0, 1, 4.9, 5, 6, 9.9, 10.1, 11])
    stream = Stream(tty=False)
    progress = Progress(stream, clock=lambda: next(times))
    for saved in range(8):
        progress.update(saved, 10 - saved)
    assert stream.getvalue().splitlines() == [
        "  0 assets saved, 10 queued", "  3 assets saved, 7 queued", "  6 assets saved, 4 queued"]


def test_progress_on_a_terminal_rewrites_one_line_and_ends_it_before_the_next_print():
    stream = Stream(tty=True)
    progress = Progress(stream, clock=lambda: 0)
    progress.update(1, 12)
    progress.update(2, 3)
    assert stream.getvalue().count("\r") == 2 and "\n" not in stream.getvalue()
    progress.print("  mirrored 1 pages, 2 assets")
    assert stream.getvalue().endswith("2 assets saved, 3 queued \n  mirrored 1 pages, 2 assets\n")
