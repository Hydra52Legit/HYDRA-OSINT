# HYDRA OSINT Toolkit

HYDRA — модульная Python-библиотека для открытой разведки (OSINT) с чистой архитектурой, переиспользуемыми API-клиентами и интерактивным CLI.

## Функции

- 🖼️ **Image Geolocation** — извлечение GPS-координат из EXIF
- 👤 **Social Media Investigation** — поиск профилей по username
- 📧 **Email Analysis** — проверка утечек в HaveIBeenPwned, поиск в Pastebin
- ✉️ **Email Verification** — проверка валидности через Hunter.io
- 🌐 **Domain Investigation** — WHOIS, DNS, поиск поддоменов через crt.sh
- 📄 **Metadata Extraction** — извлечение EXIF и метаданных файлов
- 🔍 **Google Dorking** — продвинутые операторы поиска
- 🕰️ **Wayback Machine** — исторические снимки URL через CDX API
- 🌍 **IP Geolocation** — геолокация IP и проверка чёрных списков (AbuseIPDB)
- 🕷️ **Website Scraping** — извлечение метаданных, email и entities через NLP
- 📱 **Phone Number Investigation** — валидация и Dork генерация
- 🔎 **Reverse Image Search** — ссылки на популярные сервисы
- 🗺️ **Geospatial Intelligence** — интеграция с Google Maps и OpenStreetMap

## Установка

### Через pip (рекомендуется)

```bash
git clone https://github.com/Hydra52Legit/HYDRA-OSINT.git
cd HYDRA-OSINT
pip install -e .
```

### Через requirements.txt

```bash
git clone https://github.com/Hydra52Legit/HYDRA-OSINT.git
cd HYDRA-OSINT
pip install -r requirements.txt
```

### Зависимости (опционально)

Для полной функциональности некоторых модулей:

```bash
pip install spacy
python -m spacy download en_core_web_sm
```

## Быстрый старт

### CLI

```bash
python -m hydra
```

Или:

```bash
python Master_osint.py
```

### Как библиотека

```python
from hydra.api import IPInfoClient, HaveIBeenPwnedClient

# Геолокация IP
client = IPInfoClient()
info = client.get_ip_info("8.8.8.8")
print(info)

# Проверка утечек email
hibp = HaveIBeenPwnedClient(api_key="YOUR_KEY")
breaches = hibp.breached_account("user@example.com")
print(breaches)
```

## Настройка API ключей

Установите переменные окружения перед запуском:

```bash
export HYDRA_HIBP_API_KEY="your_key"
export HYDRA_HUNTER_IO_API_KEY="your_key"
export HYDRA_ABUSEIPDB_API_KEY="your_key"
export HYDRA_IPINFO_API_KEY="your_key"
```

Или создайте `.env` файл в директории проекта:

```bash
HYDRA_HIBP_API_KEY=your_key
HYDRA_HUNTER_IO_API_KEY=your_key
HYDRA_ABUSEIPDB_API_KEY=your_key
HYDRA_IPINFO_API_KEY=your_key
```

## Актуальные OSINT API

Используйте эти API для современных расследований:

### Email & Breach Detection
- **HaveIBeenPwned API** — https://haveibeenpwned.com/API/v3
- **Hunter.io Email Verification** — https://hunter.io/api
- **Pastebin Scraping** — https://scrape.pastebin.com/api_scraping.php

### IP & Network Intelligence
- **IPInfo.io** — https://ipinfo.io/developers
- **AbuseIPDB** — https://www.abuseipdb.com/api
- **MaxMind GeoIP2** — https://dev.maxmind.com/geoip/geoip2/web-services/

### Domain & DNS
- **crt.sh Certificate Transparency** — https://crt.sh/
- **WHOIS Protocol** — https://www.whois.net/
- **DNSdumpster** — https://dnsdumpster.com/
- **Shodan** — https://www.shodan.io/

### Web Archive & Historical Data
- **Wayback Machine CDX API** — https://archive.org/help/wayback_api.php
- **Common Crawl** — https://commoncrawl.org/

### Search & Dorking
- **Google Search Operators** — https://support.google.com/websearch/answer/134479
- **Bing Advanced Search** — https://www.bing.com/
- **DuckDuckGo** — https://duckduckgo.com/

### Geolocation & Mapping
- **OpenStreetMap Nominatim** — https://wiki.openstreetmap.org/wiki/Nominatim
- **Google Maps API** — https://developers.google.com/maps
- **Mapbox** — https://www.mapbox.com/

### Social Media & User Recon
- **WhatsMyName.app** — https://whatsmyname.app/
- **Sherlock** — https://github.com/sherlock-project/sherlock
- **Social Bearing** — https://socialbearing.com/

### Phone Number Intelligence
- **PhoneNumberGeek** — https://www.phonenumbergeek.com/
- **TrueCaller API** — https://www.truecaller.com/

### Image & Visual Search
- **TinEye** — https://tineye.com/
- **Google Reverse Image Search** — https://images.google.com/
- **Yandex Images** — https://yandex.com/images/
- **SauceNAO** — https://saucenao.com/

## Архитектура

```
hydra/
├── __init__.py          # Экспорт API
├── __main__.py          # CLI entrypoint
├── api.py               # API клиенты (HIBP, Hunter, AbuseIPDB, IPInfo, Wayback, crt.sh)
├── cli.py               # Интерактивное меню и CLI
├── core.py              # Основные модули OSINT
├── config.py            # Управление конфигурацией и API ключами
├── utils.py             # Вспомогательные функции валидации
└── version.py           # Версия пакета

Master_osint.py          # Легковесный wrapper для запуска CLI
pyproject.toml           # Конфигурация проекта
requirements.txt         # Зависимости
```

## Использование

### Пример 1: Проверка email на утечки

```bash
python -m hydra
# Выберите опцию 3: Email Analysis
```

### Пример 2: Поиск поддоменов

```bash
python -m hydra
# Выберите опцию 5: Domain Investigation
# Введите домен: example.com
```

### Пример 3: Использование как библиотеки

```python
from hydra.api import CrtShClient

client = CrtShClient()
subdomains = client.find_subdomains("google.com")
for sub in subdomains[:10]:
    print(sub)
```

## Этические и юридические соображения

⚠️ **Важно:**
- Используйте этот инструмент только для **законных** целей
- Получайте **согласие** перед исследованием данных третьих лиц
- Соблюдайте **условия обслуживания** всех API и вебсайтов
- Не используйте для взлома, фишинга или другой противоправной деятельности
- Соблюдайте **GDPR**, **CCPA** и другие законы о защите данных

## Установка для разработки

```bash
git clone https://github.com/Hydra52Legit/HYDRA-OSINT.git
cd HYDRA-OSINT
pip install -e ".[dev]"
```

## Вклад

Приветствуются pull-request'ы, issues и suggestions!

## Лицензия

MIT License — см. LICENSE файл

## Контакты

- **GitHub Issues** — https://github.com/Hydra52Legit/HYDRA-OSINT/issues
- **Email** — hydrawork777@gmail.com

---

**Сделано с ❤️ для OSINT сообщества**
