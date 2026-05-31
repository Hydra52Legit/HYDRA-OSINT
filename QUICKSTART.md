# 🚀 Быстрый старт HYDRA OSINT

## ⚡ За 5 минут до первого использования

### 1. Клонируем репозиторий

```bash
git clone https://github.com/Hydra52Legit/HYDRA-OSINT.git
cd HYDRA-OSINT
```

### 2. Устанавливаем зависимости

```bash
pip install -r requirements.txt
```

### 3. Настраиваем API ключи (выберите способ)

#### Способ A: Автоматический скрипт (рекомендуется)

```bash
bash setup_api.sh
```

Скрипт интерактивно спросит ваши API ключи и либо создаст `.env` файл, либо добавит переменные в `~/.zshrc`.

#### Способ B: Вручную через .env файл

1. Создайте `.env` файл:

```bash
cat > .env << 'EOF'
HYDRA_HIBP_API_KEY=your_key
HYDRA_HUNTER_IO_API_KEY=your_key
HYDRA_ABUSEIPDB_API_KEY=your_key
HYDRA_IPINFO_API_KEY=your_key
EOF
```

2. Добавьте в `.gitignore`:

```bash
echo ".env" >> .gitignore
```

#### Способ C: Через переменные окружения (macOS/Linux)

```bash
cat >> ~/.zshrc << 'EOF'
export HYDRA_HIBP_API_KEY="your_key"
export HYDRA_HUNTER_IO_API_KEY="your_key"
export HYDRA_ABUSEIPDB_API_KEY="your_key"
export HYDRA_IPINFO_API_KEY="your_key"
EOF

source ~/.zshrc
```

### 4. Запускаем HYDRA

```bash
python -m hydra
```

Или:

```bash
python Master_osint.py
```

## 📚 Где получить API ключи

| API | Сайт | Стоимость | Время |
|-----|------|----------|-------|
| **HaveIBeenPwned** | https://haveibeenpwned.com/API/Key | $3.50/мес | 5 мин |
| **Hunter.io** | https://hunter.io/api | Бесплатно | 3 мин |
| **AbuseIPDB** | https://www.abuseipdb.com/api | Бесплатно | 2 мин |
| **IPInfo** | https://ipinfo.io/account/tokens | Бесплатно | 1 мин |

## 🎯 Какие модули не требуют API

Работают БЕЗ API ключей прямо сейчас:

- ✅ Image Geolocation (EXIF)
- ✅ Social Media Investigation (URL генератор)
- ✅ Google Dorking (поиск)
- ✅ Metadata Extraction (локально)
- ✅ Phone Number Investigation (валидация)
- ✅ Reverse Image Search (ссылки на сервисы)
- ✅ Geospatial Intelligence (карты)
- ✅ Wayback Machine (бесплатный API)
- ✅ Domain Investigation (crt.sh бесплатно)

## 🔧 Проверка конфигурации

```bash
python -c "from hydra.config import get_default_api_keys; import json; print(json.dumps(get_default_api_keys(), indent=2))"
```

## 📖 Использование как библиотеки

```python
from hydra.api import IPInfoClient, HaveIBeenPwnedClient

# Проверка IP
ip_client = IPInfoClient(api_key="your_key")
info = ip_client.get_ip_info("8.8.8.8")
print(info)

# Проверка email на утечки
hibp = HaveIBeenPwnedClient(api_key="your_key")
breaches = hibp.breached_account("test@example.com")
print(breaches)
```

## ⚠️ Безопасность

- **Никогда** не коммитьте .env файл в Git
- Используйте environment variables в production
- Ротируйте API ключи периодически
- Не делитесь API ключами в публичных местах

## 🆘 Если что-то не работает

1. Проверьте, что зависимости установлены:
   ```bash
   pip list | grep -E "requests|beautifulsoup|phonenumbers"
   ```

2. Проверьте, что API ключи установлены:
   ```bash
   echo $HYDRA_HIBP_API_KEY
   ```

3. Убедитесь, что вы в правильной директории:
   ```bash
   pwd  # должна быть ~/HYDRA-OSINT
   ```

4. Перезагрузите Python окружение:
   ```bash
   deactivate  # если в venv
   python -m hydra
   ```

## 📞 Поддержка

- GitHub Issues: https://github.com/Hydra52Legit/HYDRA-OSINT/issues
- Email: hydrawork777@gmail.com

---

**Готово! Теперь вы можете использовать HYDRA OSINT! 🎉**
