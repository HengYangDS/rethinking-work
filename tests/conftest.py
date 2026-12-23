"""Start the book's build when a run begins, so that the tests before its checks run meanwhile."""

import contextlib

import edition


def pytest_collection_finish(session):
    """Only a run that holds a check of the built edition compiles the book; a listing runs none."""
    if session.config.option.collectonly:
        return
    classes = {getattr(item, "cls", None) or object for item in session.items}
    if any(issubclass(cls, edition.Edition) for cls in classes):
        # A start that fails is raised again by the first check that needs the build.
        with contextlib.suppress(Exception):
            edition.start()
