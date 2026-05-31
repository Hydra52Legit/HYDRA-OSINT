## HYDRA OSINT Toolkit

HYDRA is a modular OSINT Python package derived from the original Master OSINT toolkit. It uses a cleaner architecture with reusable API clients, a compact CLI, and support for modern OSINT data sources.

The package supports:
 - image geolocation
 - social media profiling
 - email breach checks and verification
 - domain research and subdomain enumeration
 - metadata extraction
 - Google Dorking
 - Wayback Machine lookups
 - IP geolocation and abuse blacklist checks
 - website metadata scraping and entity extraction
 - reverse image search
 - geospatial intelligence
 - phone number validation



# Table of Contents

- Features

- Prerequisites

- Installation on Kali Linux

- Usage

- Module Descriptions

- API Keys Setup

- Ethical Considerations

- Contact & Support



# Features



- Extract GPS coordinates from images EXIF data.

- Investigate social media presence across 30+ platforms by username.

- Detect email breaches and dig through public pastes.

- Verify email validity using Hunter.io, ReverseContact.com, and Epieos.

- Perform WHOIS and DNS lookups, enumerate subdomains via crt.sh.

- Extract metadata from images/documents.

- Utilize Google advanced search operators (Google Dorking).

- Access archived website snapshots via Wayback Machine.

- Locate IP geolocation and retrieve abuse reports with AbuseIPDB.

- Scrape website metadata and extract named entities using spaCy NLP.

- Validate and investigate phone numbers with carrier and type information.

- Conduct reverse image searches using popular engines.

- Access powerful geospatial intelligence with Google Satellite & OpenStreetMap.


# Prerequisites

**Ensure your Kali Linux system has the following**:

- Python 3.x

- pip package manager

- Internet connection for API calls and web lookups

- Installation on Kali Linux

# Update system packages:


    sudo apt update


# Create and activate a Python virtual environment:


    virtual my_temp_venv

    source my_temp_venv/bin/activate



# Install the required Python packages:

**You can install all dependencies at once**:


    pip install requests beautifulsoup4 waybackpy spacy phonenumbers exifread tldextract python-whois dnspython
    python -m spacy download en_core_web_sm



# Save the toolkit script:

**Open Nano**

    nano master_osint.py

- **Copy the tool script via the link**:

**https://gist.github.com/techenthusiast167/a95ce477eac6eb1b0db9f22b3a55ca2c** 

**Master OSINT v2** and paste it into the nano editor, save it as **master_osint.py** by pressing **Ctrl+O, Enter, and Ctrl+X to exit**

**Master OSINT v3** is now out. You can get it via the link below:

**https://gist.github.com/techenthusiast167/5fb49b007d48cf2717bc3c12958e47b5**

- **Same installation as version2**


**Tips**:

Use python -m pip install package-name if pip is not recognized.

Always activate your virtual environment before installing libraries.

Fix missing modules using pip install [package_name] as needed.
Usage



# Running the tool:

**Note: Before ruining the tool, prepare input files**:

For the **Website Metadata and Entity Scraper**, create a file named **urls.txt** in the same directory, containing one **URL per line**. This will facilitate automating the extraction of results using the **number 10 module**.

**Run the tool**:

    python master_osint.py


You will see a menu with 14 OSINT modules plus an exit option. Enter the number of the module you want to run and follow the prompts.

**For example**:

- Enter a username to generate social media profile URLs.

- Enter an email to check breaches or verify validity.

- Enter domain names for WHOIS and DNS lookups.

- Provide image file paths for EXIF geolocation.

- Enter IP addresses for geolocation and blacklist checking.

- Use **urls.txt** file (one URL per line) in the folder for website metadata scraping.

- Results will print in the console or save to files depending on the module (e.g., metadata_output.json for website scraping).


# Module Descriptions


1. **Image Geolocation**: Extract GPS data from image EXIF or perform manual location guidance.

2. **Social Media Investigation**: Generate profile URLs on 30+ popular platforms by username.
   
3. **Email Analysis**: Detect breach status and search public pastes and Google for emails.
   
4. **Email Lookup & Verification**: Verify email data via Hunter.io and other services.
   
5. **Domain Investigation**: Retrieve WHOIS info, DNS records, and subdomain enumeration.
   
6. **Metadata Extraction**: Extract EXIF metadata and file system information from files.
   
7. **Google Dorking**: Perform advanced Google searches using powerful operators.
   
8. **Wayback Machine Lookup**: Access archived webpage snapshots.
   
9. **IP Geolocation & Blacklist Checking**: Locate IP geolocation and check abuse blacklists.
    
10. **Website Metadata & Entity Scraper**: Scrape website metadata and extract named entities using NLP.
    
11. **Phone Number Investigation**: Validate phone numbers and generate OSINT search dorks.
    
12. **Reverse Image Search**: Query multiple reverse image search engines for investigation.
   
13. **Geospatial Intelligence**: View any location coordinates or place using Google Satellite Maps and OpenStreetMap.

14. **Exit**: Safely exit the toolkit.



# Installation & Usage

Clone the repository and install dependencies:

    git clone https://github.com/techenthusiast167/Master-OSINT-Toolkit-.git
    cd Master-OSINT-Toolkit-
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt

Then run the CLI:

    python Master_osint.py

Or install as a package:

    pip install -e .
    python -m hydra

# API Keys Setup

Some modules require API keys for full functionality. Set these environment variables before running:

    export HYDRA_HIBP_API_KEY="your_key"
    export HYDRA_HUNTER_IO_API_KEY="your_key"
    export HYDRA_ABUSEIPDB_API_KEY="your_key"
    export HYDRA_IPINFO_API_KEY="your_key"  # optional

**Registration links:**

- **HaveIBeenPwned**: https://haveibeenpwned.com/API/Key — breach checks
- **Hunter.io**: https://hunter.io/api — email verification
- **AbuseIPDB**: https://www.abuseipdb.com/api — IP blacklist reports
- **IPInfo**: https://ipinfo.io/account/home — geolocation data

**Security Note**: Never hardcode API keys in code. Use environment variables or `.env` files (add to `.gitignore`).

# Актуальные OSINT API и инструменты

Используйте эти актуальные API для современных OSINT-исследований:

## Email & Breach Data

- **HaveIBeenPwned API**: https://haveibeenpwned.com/API — Проверка утечек данных и скомпрометированных аккаунтов
- **Hunter.io**: https://hunter.io/api — Поиск и верификация рабочих email-адресов
- **ReverseContact**: https://www.reversecontact.com/ — Обратный поиск контактов
- **Epieos**: https://epieos.com/ — Email OSINT инструмент

## IP & Network Intelligence

- **AbuseIPDB**: https://www.abuseipdb.com/api — Проверка репутации IP-адресов
- **IPInfo**: https://ipinfo.io/developers — Геолокация и метаданные IP
- **MaxMind GeoIP2**: https://www.maxmind.com/en/geoip2-databases — Коммерческая база геолокации
- **Shodan**: https://www.shodan.io/api — Поиск устройств подключённых к интернету

## Domain & DNS

- **crt.sh**: https://crt.sh/ — Поиск сертификатов и поддоменов
- **WHOIS databases**: https://www.whois.com/whois/ — Информация о регистрации доменов
- **DNSdumpster**: https://dnsdumpster.com/ — Рекогносцировка DNS

## Web Archives

- **Wayback Machine CDX API**: https://archive.org/help/wayback_api.php — Архивные снимки сайтов
- **Common Crawl**: https://commoncrawl.org/ — Веб-архив в масштабе Интернета

## Content & Paste Sites

- **Pastebin API**: https://pastebin.com/api — Поиск утечек и паст-контента
- **GitHub**: https://api.github.com — Поиск в исходном коде и конфигурациях
- **Google Dorking**: https://support.google.com/websearch/answer/134479 — Продвинутый поиск

## Geospatial & Maps

- **Google Maps API**: https://developers.google.com/maps — Картографические данные
- **OpenStreetMap Nominatim**: https://wiki.openstreetmap.org/wiki/Nominatim — Геокодирование и поиск мест
- **Google Earth/Satellite**: https://earth.google.com/ — Спутниковые снимки

## Media & Image Search

- **TinEye**: https://tineye.com/ — Обратный поиск изображений
- **Google Reverse Image Search**: https://images.google.com/ — Google поиск по изображению
- **Yandex Images**: https://yandex.com/images/ — Яндекс поиск по картинкам
- **SauceNAO**: https://saucenao.com/ — Поиск источников изображений

## Phone & Telecom

- **NumVerify**: https://numverify.com/ — Валидация телефонных номеров
- **NeustarLivestream**: https://www.nustarlivestream.com/ — Поиск по номерам

## Social Media

- **Sherlock**: https://github.com/sherlock-project/sherlock — Поиск пользователя по username
- **WhatsMyName**: https://whatsmyname.app/ — Поиск профилей по username
- **Social Bearing**: https://socialbearing.com/ — Twitter OSINT
- **Tweetdeck**: https://tweetdeck.com/ — Twitter мониторинг

## Specialized Tools

- **ExifTool**: https://exiftool.org/ — Извлечение метаданных из файлов
- **Maltego**: https://www.maltego.com/ — Платформа для OSINT и трансформаций
- **Spiderfoot**: https://www.spiderfoot.net/ — Автоматизированная реконносцировка
- **OSINT Framework**: https://osintframework.com/ — Навигационный справочник инструментов



Use this tool responsibly for legal and educational research only.
Obtain consent before investigating third-party data.

Do not use for any illegal purposes or to infringe on privacy.

Comply with the terms of service of all websites and APIs involved.
Contact & Support


**Contributing**:

Contributions, suggestions, and bug reports are welcome! Please open an issue or submit a pull request.

**Contact**:

Follow me on LinkedIn for updates and future releases.

**LinkedIn**: http://linkedin.com/in/tech-enthusiast-669279263

**Email**: preciousvincentct@gmail.com


- - - 
- - - 

# MASTER OSINT advance V4, V5, V6 with new modules are out. 

**kindly check them out via the link below**: 

**https://github.com/techenthusiast167/MASTER-OSINTv4-/blob/main/README.md**

