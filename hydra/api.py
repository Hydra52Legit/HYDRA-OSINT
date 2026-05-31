import json
from datetime import datetime
from urllib.parse import quote_plus

import requests

from .config import get_api_key


class HydraApiError(Exception):
    pass


class BaseClient:
    DEFAULT_HEADERS = {
        "User-Agent": "HYDRA-OSINT/0.1 (+https://github.com/techenthusiast167/Master-OSINT-Toolkit-)"
    }

    def __init__(self, session: requests.Session | None = None):
        self.session = session or requests.Session()
        self.session.headers.update(self.DEFAULT_HEADERS)

    def request(self, method: str, url: str, **kwargs):
        try:
            response = self.session.request(method, url, timeout=15, **kwargs)
            response.raise_for_status()
            return response
        except requests.HTTPError as exc:
            raise HydraApiError(f"HTTP error {exc.response.status_code} for {url}") from exc
        except requests.RequestException as exc:
            raise HydraApiError(f"Network error for {url}: {exc}") from exc


class IPInfoClient(BaseClient):
    def __init__(self, api_key: str = None, session: requests.Session | None = None):
        super().__init__(session)
        self.api_key = api_key or get_api_key("HYDRA_IPINFO_API_KEY")

    def get_ip_info(self, ip: str) -> dict:
        token = f"?token={self.api_key}" if self.api_key else ""
        url = f"https://ipinfo.io/{ip}/json{token}"
        response = self.request("GET", url)
        return response.json()


class AbuseIPDBClient(BaseClient):
    def __init__(self, api_key: str = None, session: requests.Session | None = None):
        super().__init__(session)
        self.api_key = api_key or get_api_key("HYDRA_ABUSEIPDB_API_KEY")

    def check_ip(self, ip: str, max_age_days: int = 90) -> dict:
        if not self.api_key:
            raise HydraApiError("AbuseIPDB API key is required. Set HYDRA_ABUSEIPDB_API_KEY.")
        url = "https://api.abuseipdb.com/api/v2/check"
        params = {"ipAddress": ip, "maxAgeInDays": max_age_days}
        headers = {"Accept": "application/json", "Key": self.api_key}
        response = self.request("GET", url, params=params, headers=headers)
        return response.json().get("data", {})


class HaveIBeenPwnedClient(BaseClient):
    def __init__(self, api_key: str = None, session: requests.Session | None = None):
        super().__init__(session)
        self.api_key = api_key or get_api_key("HYDRA_HIBP_API_KEY")

    def breached_account(self, email: str) -> list[dict]:
        if not self.api_key:
            raise HydraApiError("HaveIBeenPwned API key required. Set HYDRA_HIBP_API_KEY.")
        url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{quote_plus(email)}"
        headers = {"hibp-api-key": self.api_key, "user-agent": self.DEFAULT_HEADERS["User-Agent"]}
        response = self.request("GET", url, headers=headers)
        return response.json()


class HunterClient(BaseClient):
    def __init__(self, api_key: str = None, session: requests.Session | None = None):
        super().__init__(session)
        self.api_key = api_key or get_api_key("HYDRA_HUNTER_IO_API_KEY")

    def verify_email(self, email: str) -> dict:
        if not self.api_key:
            raise HydraApiError("Hunter.io API key required. Set HYDRA_HUNTER_IO_API_KEY.")
        url = "https://api.hunter.io/v2/email-verifier"
        params = {"email": email, "api_key": self.api_key}
        response = self.request("GET", url, params=params)
        return response.json().get("data", {})


class WaybackClient(BaseClient):
    def get_snapshots(self, url: str, limit: int = 10) -> list[dict]:
        formatted = quote_plus(url)
        api_url = f"http://web.archive.org/cdx/search/cdx?url={formatted}&output=json&limit={limit}&collapse=digest"
        response = self.request("GET", api_url)
        data = response.json()
        headers = data[0] if data else []
        results = []
        for row in data[1:]:
            values = dict(zip(headers, row))
            timestamp = values.get("timestamp")
            try:
                captured = datetime.strptime(timestamp, "%Y%m%d%H%M%S")
                values["captured_at"] = captured.isoformat()
            except Exception:
                values["captured_at"] = timestamp
            values["archive_url"] = f"https://web.archive.org/web/{timestamp}/{url}"
            results.append(values)
        return results


class CrtShClient(BaseClient):
    def find_subdomains(self, domain: str) -> list[str]:
        url = f"https://crt.sh/?q=%25.{domain}&output=json"
        response = self.request("GET", url)
        entries = response.json()
        subdomains = set()
        for entry in entries:
            name_val = entry.get("name_value", "")
            for sub in str(name_val).split("\n"):
                sub = sub.strip().strip('.')
                if sub.endswith('.' + domain) or sub == domain:
                    subdomains.add(sub)
        return sorted(subdomains)


class WebSearchClient(BaseClient):
    def search_pastebin(self, query: str, limit: int = 50) -> list[str]:
        url = "https://scrape.pastebin.com/api_scraping.php"
        params = {"limit": limit}
        response = self.request("GET", url, params=params)
        return [paste.get("key") for paste in response.json() if paste.get("key")]

    def raw_paste_text(self, paste_key: str) -> str:
        url = f"https://pastebin.com/raw/{paste_key}"
        response = self.request("GET", url)
        return response.text
