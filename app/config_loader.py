from dotenv import dotenv_values


__all__ = []

def load_config(config_name):
    config = dict(dotenv_values(config_name))
    for k, v in config.items():
        if "port" in k.lower():
            config[k] = int(v)

    return config