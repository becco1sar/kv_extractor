from load_configuration import load_config
def test_load_config():
    config = load_config()
    assert isinstance(config, dict), "Config should be a dictionary"
    assert 'api_url' in config, "Config should contain 'api_url'"
    assert 'timeout' in config, "Config should contain 'timeout'"
    assert 'api_key' in config, "Config should contain 'api_key'"