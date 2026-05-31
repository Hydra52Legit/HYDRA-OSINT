import json
import os
import re
import time
import webbrowser
from urllib.parse import quote_plus
from datetime import datetime

from bs4 import BeautifulSoup

from .api import (
    AbuseIPDBClient,
    CrtShClient,
    HunterClient,
    HaveIBeenPwnedClient,
    IPInfoClient,
    WaybackClient,
    WebSearchClient,
    HydraApiError,
)
from .utils import ensure_url_scheme, is_valid_email, is_valid_ip, normalize_domain

try:
    import spacy
    SPACY_NLP = spacy.load("en_core_web_sm")
    SPACY_ENABLED = True
except Exception:
    SPACY_ENABLED = False

try:
    import phonenumbers
    from phonenumbers import carrier, geocoder, number_type, PhoneNumberType
    PHONENUMBERS_ENABLED = True
except ImportError:
    PHONENUMBERS_ENABLED = False


BLUE = "\033[34m"
WHITE = "\033[37m"
RESET = "\033[0m"
BOLD_BLUE = "\033[1;34m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"


def print_logo() -> None:
    logo = BOLD_BLUE + r"""
  __  __           _____ _______ ______ _____      ____   _____ _____ _   _ _______
 |  \/  |   /\    / ____|__   __|  ____|  __ \    / __ \ / ____|_   _| \ | |__ __|
 | \  / |  /  \  | (___    | |  | |__  | |__) |  | |  | | (___   | | |  \| | | |
 | |\/| | / /\ \  \___ \   | |  |  __| |  _  /   | |  | |\___ \  | | | . ` | | |
 | |  | |/ ____ \ ____) |  | |  | |____| | \ \   | |__| |____) |_| |_| |\  | | |
 |_|  |_/_/    \_\_____/   |_|  |______|_|  \_\   \____/|_____/|_____|_| \_| |_|
""" + RESET
    print(logo)
    print()
    print(f"{BLUE}Welcome to HYDRA OSINT Toolkit!{RESET}\n")
    print(f"{BOLD_BLUE}Modular OSINT architecture with API clients and CLI utilities.{RESET}\n")
    print(f"{YELLOW}Use environment variables for API keys and stay within legal boundaries.{RESET}\n")


def print_blue_heading(text: str, description: str = "") -> None:
    print(f"\n{BOLD_BLUE}[ {text} ]{RESET}")
    if description:
        print(f"{description}\n")


def print_menu() -> None:
    options = [
        "Image Geolocation",
        "Social Media Investigation",
        "Email Analysis",
        "Email Lookup & Verification",
        "Domain Investigation",
        "Metadata Extraction",
        "Google Dorking",
        "Wayback Machine Lookup",
        "IP Geolocation & Blacklist Check",
        "Website Metadata & Entity Scraper",
        "Phone Number Investigation",
        "Reverse Image Search",
        "Geospatial Intelligence",
        "Exit",
    ]
    print("\nChoose an OSINT module:\n")
    for i, opt in enumerate(options, 1):
        print(f"{WHITE}[{BLUE}{i}{WHITE}]{RESET} {opt}")
    print()


def input_menu_choice() -> str:
    return input(f"Select option {WHITE}[{BLUE}1-14{WHITE}]{RESET}: ").strip()


# Module 1: Image Geolocation

def image_geolocation() -> None:
    try:
        import exifread
    except ImportError:
        print(f"{RED}Missing dependency: exifread. Install with pip install exifread{RESET}")
        return

    print_blue_heading(
        "IMAGE GEOLOCATION",
        "Extract GPS coordinates from image EXIF metadata."
    )
    img_path = input("Enter path to image file: ").strip()
    if not os.path.exists(img_path):
        print(f"{RED}File not found: {img_path}{RESET}")
        return

    try:
        with open(img_path, "rb") as f:
            tags = exifread.process_file(f)
            gps_latitude_ref = tags.get("GPS GPSLatitudeRef")
            gps_latitude = tags.get("GPS GPSLatitude")
            gps_longitude_ref = tags.get("GPS GPSLongitudeRef")
            gps_longitude = tags.get("GPS GPSLongitude")

            if gps_latitude and gps_latitude_ref and gps_longitude and gps_longitude_ref:
                def convert_to_degrees(value):
                    d = float(value.values[0].num) / float(value.values[0].den)
                    m = float(value.values[1].num) / float(value.values[1].den)
                    s = float(value.values[2].num) / float(value.values[2].den)
                    return d + (m / 60.0) + (s / 3600.0)

                lat = convert_to_degrees(gps_latitude)
                lon = convert_to_degrees(gps_longitude)
                if gps_latitude_ref.values[0] == "S":
                    lat *= -1
                if gps_longitude_ref.values[0] == "W":
                    lon *= -1

                print(f"{GREEN}GPS data found:{RESET}")
                print(f"  Latitude: {lat}")
                print(f"  Longitude: {lon}")
                print(f"{BLUE}Google Maps: https://www.google.com/maps/search/?api=1&query={lat},{lon}{RESET}")
            else:
                print(f"{YELLOW}No GPS EXIF metadata found in this image.{RESET}")
    except Exception as exc:
        print(f"{RED}Image processing failed: {exc}{RESET}")


# Module 2: Social Media Investigation

def social_media_investigation() -> None:
    print_blue_heading(
        "SOCIAL MEDIA INVESTIGATION",
        "Generate common social profile URLs for a username."
    )
    username = input("Enter username: ").strip()
    if not username:
        print(f"{RED}No username entered.{RESET}")
        return

    platforms = {
        "Facebook": f"https://facebook.com/{username}",
        "Twitter": f"https://twitter.com/{username}",
        "Instagram": f"https://instagram.com/{username}",
        "Telegram": f"https://t.me/{username}",
        "LinkedIn": f"https://linkedin.com/in/{username}",
        "GitHub": f"https://github.com/{username}",
        "Reddit": f"https://reddit.com/user/{username}",
        "TikTok": f"https://www.tiktok.com/@{username}",
        "VK": f"https://vk.com/{username}",
        "Pinterest": f"https://www.pinterest.com/{username}",
        "Medium": f"https://medium.com/@{username}",
        "Steam": f"https://steamcommunity.com/id/{username}",
        "YouTube": f"https://www.youtube.com/{username}",
    }
    for name, url in platforms.items():
        print(f"{BLUE}{name.ljust(12)}:{RESET} {url}")
    print(f"{YELLOW}Tip: use tools such as https://whatsmyname.app for wider username recon.{RESET}")


# Module 3: Email Analysis

def email_analysis() -> None:
    print_blue_heading(
        "EMAIL ANALYSIS",
        "Check email breaches and search public paste content."
    )
    email = input("Enter email address: ").strip()
    if not is_valid_email(email):
        print(f"{RED}Invalid email format.{RESET}")
        return

    hibp = HaveIBeenPwnedClient()
    try:
        breaches = hibp.breached_account(email)
        if breaches:
            print(f"{GREEN}Found {len(breaches)} breach(es):{RESET}")
            for breach in breaches:
                print(f" - {BLUE}{breach.get('Name')}{RESET} ({breach.get('BreachDate')})")
        else:
            print(f"{GREEN}No breaches found.{RESET}")
    except HydraApiError as exc:
        print(f"{YELLOW}{exc}{RESET}")

    print(f"\n{BLUE}Searching Pastebin for email occurrences...{RESET}")
    search_client = WebSearchClient()
    try:
        keys = search_client.search_pastebin(email, limit=30)
        matches = []
        for key in keys:
            content = search_client.raw_paste_text(key)
            if email.lower() in content.lower():
                matches.append(f"https://pastebin.com/raw/{key}")
                if len(matches) >= 5:
                    break
        if matches:
            print(f"{GREEN}Found {len(matches)} matching paste(s):{RESET}")
            for url in matches:
                print(f" - {url}")
        else:
            print(f"{YELLOW}No matching Pastebin entries found.{RESET}")
    except HydraApiError as exc:
        print(f"{YELLOW}Pastebin lookup skipped: {exc}{RESET}")

    webbrowser.open(f"https://www.google.com/search?q=\"{email}\"")


# Module 4: Email Lookup & Verification

def email_lookup_and_verification() -> None:
    print_blue_heading(
        "EMAIL LOOKUP & VERIFICATION",
        "Verify email validity using Hunter.io."
    )
    email = input("Enter email address: ").strip()
    if not is_valid_email(email):
        print(f"{RED}Invalid email format.{RESET}")
        return

    hunter = HunterClient()
    try:
        data = hunter.verify_email(email)
        print(f"Status: {WHITE}{data.get('status', 'N/A')}{RESET}")
        print(f"Result: {WHITE}{data.get('result', 'N/A')}{RESET}")
        print(f"Score: {WHITE}{data.get('score', 'N/A')}{RESET}")
        print(f"Disposable: {WHITE}{data.get('disposable', 'N/A')}{RESET}")
    except HydraApiError as exc:
        print(f"{YELLOW}{exc}{RESET}")
    print(f"{BLUE}Manual lookup: https://www.reversecontact.com/ and https://epieos.com/{RESET}")


# Module 5: Domain Investigation

def domain_investigation() -> None:
    try:
        import tldextract
        import whois
        import dns.resolver
    except ImportError as exc:
        print(f"{RED}Missing package: {exc}. Install tldextract, python-whois, dnspython.{RESET}")
        return

    print_blue_heading(
        "DOMAIN INVESTIGATION",
        "Discover WHOIS details, DNS records and subdomains."
    )
    domain_input = input("Enter domain or URL: ").strip()
    domain = normalize_domain(domain_input)
    if not domain:
        print(f"{RED}Invalid domain.{RESET}")
        return

    print(f"{BLUE}Analyzing:{RESET} {domain}")
    try:
        whois_data = whois.whois(domain)
        registrar = whois_data.registrar or "N/A"
        print(f"Registrar: {WHITE}{registrar}{RESET}")
        creation_date = whois_data.creation_date
        if isinstance(creation_date, list):
            creation_date = creation_date[0]
        print(f"Created: {WHITE}{creation_date}{RESET}")
        print(f"Name servers: {WHITE}{whois_data.name_servers}{RESET}")
    except Exception as exc:
        print(f"{YELLOW}WHOIS lookup failed: {exc}{RESET}")

    try:
        for record in ["A", "MX", "NS"]:
            answers = dns.resolver.resolve(domain, record)
            print(f"{BLUE}{record} records:{RESET}")
            for answer in answers:
                print(f" - {WHITE}{answer.to_text()}{RESET}")
    except Exception:
        pass

    crtsh = CrtShClient()
    try:
        subdomains = crtsh.find_subdomains(domain)
        print(f"{GREEN}Found {len(subdomains)} subdomain(s).{RESET}")
        for sub in subdomains[:20]:
            print(f" - {sub}")
    except HydraApiError as exc:
        print(f"{YELLOW}{exc}{RESET}")


# Module 6: Metadata Extraction

def metadata_extraction() -> None:
    try:
        import exifread
    except ImportError:
        print(f"{RED}Missing dependency: exifread. Install with pip install exifread{RESET}")
        return

    print_blue_heading(
        "METADATA EXTRACTION",
        "Extract EXIF metadata from images or inspect file timestamps."
    )
    path = input("Enter path to file: ").strip()
    if not os.path.exists(path):
        print(f"{RED}File not found: {path}{RESET}")
        return

    with open(path, "rb") as f:
        tags = exifread.process_file(f, details=False)
        if tags:
            for tag, value in tags.items():
                print(f"{BLUE}{tag.ljust(30)}:{RESET} {value}")
        else:
            stats = os.stat(path)
            print(f"Size: {stats.st_size} bytes")
            print(f"Created: {datetime.fromtimestamp(stats.st_ctime)}")
            print(f"Modified: {datetime.fromtimestamp(stats.st_mtime)}")
            print(f"{YELLOW}No EXIF tags found. Use ExifTool for deeper analysis.{RESET}")


# Module 7: Google Dorking

def google_dorking() -> None:
    print_blue_heading(
        "GOOGLE DORKING",
        "Create advanced search queries for reconnaissance."
    )
    examples = [
        'site:example.com confidential',
        'filetype:pdf "internal use only"',
        'intitle:"index of" passwords',
        'inurl:admin inurl:login',
    ]
    for example in examples:
        print(f" - {WHITE}{example}{RESET}")
    query = input("Enter a Google dork query: ").strip()
    if query:
        webbrowser.open(f"https://www.google.com/search?q={quote_plus(query)}")
    else:
        print(f"{YELLOW}No query entered.{RESET}")


# Module 8: Wayback Machine Lookup

def wayback_machine_lookup() -> None:
    print_blue_heading(
        "WAYBACK MACHINE LOOKUP",
        "List archived snapshots for a URL."
    )
    url = input("Enter URL: ").strip()
    url = ensure_url_scheme(url)
    if not url:
        print(f"{RED}Invalid URL.{RESET}")
        return

    service = WaybackClient()
    try:
        snapshots = service.get_snapshots(url)
        if snapshots:
            for snap in snapshots:
                print(f" - {BLUE}{snap.get('archive_url')}{RESET} captured={snap.get('captured_at')}")
        else:
            print(f"{YELLOW}No snapshots found.{RESET}")
    except HydraApiError as exc:
        print(f"{YELLOW}{exc}{RESET}")


# Module 9: IP Geolocation & Blacklist Check

def ip_geolocation_blacklist() -> None:
    print_blue_heading(
        "IP GEOLOCATION & BLACKLIST CHECK",
        "Lookup IP geolocation and abuse data."
    )
    ip = input("Enter IP address: ").strip()
    if not is_valid_ip(ip):
        print(f"{RED}Invalid IP address.{RESET}")
        return

    ipinfo = IPInfoClient()
    try:
        geo = ipinfo.get_ip_info(ip)
        for key in ["ip", "city", "region", "country", "loc", "org", "timezone"]:
            print(f"{BLUE}{key.title().ljust(9)}:{RESET} {WHITE}{geo.get(key, 'N/A')}{RESET}")
    except HydraApiError as exc:
        print(f"{YELLOW}{exc}{RESET}")

    abuse = AbuseIPDBClient()
    try:
        report = abuse.check_ip(ip)
        score = report.get("abuseConfidenceScore", 0)
        print(f"{BLUE}AbuseConfidenceScore:{RESET} {WHITE}{score}{RESET}")
    except HydraApiError as exc:
        print(f"{YELLOW}{exc}{RESET}")


# Module 10: Website Metadata & Entity Scraper

def website_metadata_and_entity_scraper() -> None:
    print_blue_heading(
        "WEBSITE METADATA & ENTITY SCRAPER",
        "Scrape URLs from urls.txt and extract metadata and entities."
    )
    if not os.path.exists("urls.txt"):
        print(f"{RED}Create a urls.txt file with one URL per line.{RESET}")
        return

    with open("urls.txt", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    if not urls:
        print(f"{YELLOW}urls.txt is empty.{RESET}")
        return

    def extract_emails(text: str) -> list[str]:
        return sorted(set(re.findall(r"[\w\.-]+@[\w\.-]+\.\w+", text, re.I)))

    def extract_entities(text: str, labels: list[str]) -> list[str]:
        if not SPACY_ENABLED:
            return []
        doc = SPACY_NLP(text)
        return sorted({ent.text for ent in doc.ents if ent.label_ in labels})

    results = {}
    headers = {"User-Agent": "HYDRA-OSINT/0.1"}
    for url in urls:
        target = ensure_url_scheme(url)
        print(f"Scraping {target}...")
        try:
            import requests
            response = requests.get(target, headers=headers, timeout=15)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            text = soup.get_text(separator=" ", strip=True)
            results[target] = {
                "title": soup.title.string.strip() if soup.title else "N/A",
                "emails": extract_emails(response.text),
                "names": extract_entities(text, ["PERSON"]),
                "locations": extract_entities(text, ["GPE", "LOC"]),
            }
            print(f"{GREEN}OK{RESET}")
        except Exception as exc:
            print(f"{YELLOW}Failed: {exc}{RESET}")
            results[target] = {"error": str(exc)}

    with open("metadata_output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"{GREEN}Saved results to metadata_output.json{RESET}")


# Module 11: Phone Number Investigation

def phone_number_lookup() -> None:
    if not PHONENUMBERS_ENABLED:
        print(f"{RED}Install phonenumbers to use this module: pip install phonenumbers{RESET}")
        return

    print_blue_heading(
        "PHONE NUMBER INVESTIGATION",
        "Validate a phone number and generate OSINT search dorks."
    )
    number = input("Enter phone number with country code: ").strip()
    if not number:
        print(f"{RED}No number entered.{RESET}")
        return

    try:
        parsed = phonenumbers.parse(number, None)
        print(f"Valid: {WHITE}{BLUE}{phonenumbers.is_valid_number(parsed)}{RESET}")
        print(f"International: {WHITE}{phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}{RESET}")
        print(f"National: {WHITE}{phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL)}{RESET}")
        print(f"Carrier: {WHITE}{carrier.name_for_number(parsed, 'en')}{RESET}")
        e164 = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
        print(f"{BLUE}Google dorks:{RESET} \"{e164}\" OR \"{re.sub(r'\D', '', e164)}\"")
    except Exception as exc:
        print(f"{RED}Parsing failed: {exc}{RESET}")


# Module 12: Reverse Image Search

def reverse_image_search() -> None:
    print_blue_heading(
        "REVERSE IMAGE SEARCH",
        "Popular reverse image search services."
    )
    engines = {
        "Google Images": "https://images.google.com/",
        "TinEye": "https://tineye.com/",
        "Yandex": "https://yandex.com/images/",
        "Bing Visual Search": "https://www.bing.com/images/discover",
        "SauceNAO": "https://saucenao.com/",
    }
    for name, url in engines.items():
        print(f"{BLUE}{name.ljust(18)}:{RESET} {url}")


# Module 13: Geospatial Intelligence

def geospatial_intelligence() -> None:
    print_blue_heading(
        "GEOSPATIAL INTELLIGENCE",
        "Open coordinates or a place name in map services."
    )
    query = input("Enter coordinates or place name: ").strip()
    if not query:
        print(f"{RED}No input entered.{RESET}")
        return

    if "," in query:
        parts = [part.strip() for part in query.split(",")]
        if len(parts) == 2:
            try:
                lat = float(parts[0])
                lon = float(parts[1])
                query_text = f"{lat},{lon}"
            except ValueError:
                query_text = query
        else:
            query_text = query
    else:
        query_text = query

    google_url = f"https://www.google.com/maps/search/?api=1&query={quote_plus(query_text)}"
    osm_url = f"https://www.openstreetmap.org/search?query={quote_plus(query_text)}"
    webbrowser.open(google_url)
    webbrowser.open(osm_url)
    print(f"{GREEN}Opened map views for {query_text}.{RESET}")
