
from langporter.config import Settings
from langporter.core import test_connections

def test_settings_defaults():
    s = Settings()
    assert s.batch == 500

def test_fake_connections():
    # Expect failure with empty URLs/keys, but function should not crash
    s = Settings()
    ok = test_connections(s, verbose=False)
    assert ok in (True, False)
