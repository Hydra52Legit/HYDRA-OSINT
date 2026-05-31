#!/bin/bash
# HYDRA API Key Setup Script
# Автоматическая установка API ключей для HYDRA OSINT Toolkit

set -e

echo "🔐 HYDRA API Key Configuration"
echo "=============================="
echo ""

# Проверяем, где мы находимся
if [ ! -f "Master_osint.py" ]; then
    echo "❌ Ошибка: Вы должны быть в папке HYDRA-OSINT"
    echo "Используйте: cd HYDRA-OSINT && bash setup_api.sh"
    exit 1
fi

# Способ 1: .env файл в папке проекта
echo "📝 Способ 1: Создать .env файл (локально для проекта)"
echo ""
read -p "Хотите создать .env файл? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    # Проверяем, существует ли .env
    if [ -f ".env" ]; then
        read -p ".env уже существует. Перезаписать? (y/n) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            echo "⏭️  Пропускаем .env"
        fi
    fi
    
    echo ""
    echo "Введите ваши API ключи (или нажимайте Enter для пропуска):"
    echo ""
    
    read -p "HaveIBeenPwned API Key (https://haveibeenpwned.com/API/Key): " HIBP_KEY
    read -p "Hunter.io API Key (https://hunter.io/api): " HUNTER_KEY
    read -p "AbuseIPDB API Key (https://www.abuseipdb.com/api): " ABUSEIPDB_KEY
    read -p "IPInfo.io API Key (https://ipinfo.io/account/tokens): " IPINFO_KEY
    
    cat > .env << EOF
# HYDRA OSINT API Keys
# Generated on $(date)

# HaveIBeenPwned - Email breach checking
HYDRA_HIBP_API_KEY="${HIBP_KEY:-}"

# Hunter.io - Email verification
HYDRA_HUNTER_IO_API_KEY="${HUNTER_KEY:-}"

# AbuseIPDB - IP reputation checking
HYDRA_ABUSEIPDB_API_KEY="${ABUSEIPDB_KEY:-}"

# IPInfo.io - IP geolocation
HYDRA_IPINFO_API_KEY="${IPINFO_KEY:-}"
EOF
    
    echo "✅ .env файл создан!"
    echo ""
    
    # Добавляем .env в .gitignore
    if grep -q "^\.env$" .gitignore 2>/dev/null; then
        echo "✓ .env уже в .gitignore"
    else
        echo ".env" >> .gitignore
        echo "✓ Добавлено .env в .gitignore"
    fi
fi

echo ""
echo "📌 Способ 2: Установить переменные окружения (глобально)"
echo ""
read -p "Хотите добавить переменные в ~/.zshrc? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    read -p "HaveIBeenPwned API Key: " HIBP_KEY
    read -p "Hunter.io API Key: " HUNTER_KEY
    read -p "AbuseIPDB API Key: " ABUSEIPDB_KEY
    read -p "IPInfo.io API Key: " IPINFO_KEY
    
    cat >> ~/.zshrc << EOF

# HYDRA OSINT API Keys (added $(date))
[ ! -z "$HIBP_KEY" ] && export HYDRA_HIBP_API_KEY="$HIBP_KEY"
[ ! -z "$HUNTER_KEY" ] && export HYDRA_HUNTER_IO_API_KEY="$HUNTER_KEY"
[ ! -z "$ABUSEIPDB_KEY" ] && export HYDRA_ABUSEIPDB_API_KEY="$ABUSEIPDB_KEY"
[ ! -z "$IPINFO_KEY" ] && export HYDRA_IPINFO_API_KEY="$IPINFO_KEY"
EOF
    
    echo "✅ Добавлено в ~/.zshrc"
    echo "Перезагрузите шелл: source ~/.zshrc"
fi

echo ""
echo "📦 Установка зависимостей Python..."
echo ""
pip install -r requirements.txt

echo ""
echo "🎉 Готово!"
echo ""
echo "Используйте HYDRA командой:"
echo "  python -m hydra"
echo ""
echo "Или напрямую:"
echo "  python Master_osint.py"
echo ""
