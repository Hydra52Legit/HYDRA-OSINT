import os


def get_api_key(name: str, default: str = "") -> str:
    return os.getenv(name, default).strip()


def get_default_api_keys() -> dict:
    return {
        "hibp": get_api_key("HYDRA_HIBP_API_KEY"),
        "hunter": get_api_key("HYDRA_HUNTER_IO_API_KEY"),
        "abuseipdb": get_api_key("HYDRA_ABUSEIPDB_API_KEY"),
        "ipinfo": get_api_key("HYDRA_IPINFO_API_KEY"),
    }
