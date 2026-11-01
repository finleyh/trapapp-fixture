"""File names with a direction override must be refused by the upload check."""
from trapapp.upload import safe_name


def test_direction_override_is_refused():
    assert not safe_name("report‮fdp.exe")
