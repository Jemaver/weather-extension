#!/bin/bash

# Кольори для виводу
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Функція для виводу повідомлень
print_message() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "${BLUE}================================${NC}"
    echo -e "${BLUE}  Weather Extension Installer  ${NC}"
    echo -e "${BLUE}================================${NC}"
}

print_header

print_message "Встановлення Weather Extension для Ubuntu..."

# Встановлюємо залежності
print_message "Встановлюємо залежності..."
sudo apt update
sudo apt install -y python3-gi python3-requests gir1.2-appindicator3-0.1 gir1.2-gtk-3.0

# Створюємо необхідні директорії
print_message "Створення директорій..."
mkdir -p ~/.local/bin
mkdir -p ~/.config/autostart
mkdir -p ~/.config/weather-extension

# Копіюємо файли
print_message "Копіювання файлів..."
cp weather_app.py ~/.local/bin/
chmod +x ~/.local/bin/weather_app.py

cp config.json ~/.config/weather-extension/

# Створюємо desktop файл для автозапуску
print_message "Створення desktop файлу для автозапуску..."
cat > ~/.config/autostart/weather-extension.desktop << EOF
[Desktop Entry]
Name=Weather Extension
Comment=Показує погоду в статус-барі Ubuntu
Exec=python3 $HOME/.local/bin/weather_app.py
Icon=weather-clear
Terminal=false
Type=Application
Categories=Utility;
StartupNotify=false
X-GNOME-Autostart-enabled=true
X-GNOME-Autostart-Delay=10
EOF

print_message "✅ Базова установка завершена!"
echo ""
print_warning "ВАЖЛИВО: Не забудьте:"
echo "1. Отримати API ключ на https://openweathermap.org/api"
echo "2. Відредагувати ~/.config/weather-extension/config.json"
echo "3. Вказати свій API ключ і місто"
echo ""
print_message "Варіанти запуску:"
echo "1. Ручний запуск: python3 ~/.local/bin/weather_app.py"
echo "2. Автозапуск: перезавантажте систему"
echo "3. Systemd сервіс: ./install-service.sh (рекомендовано)"
echo ""
print_message "Для встановлення як systemd сервіс (рекомендовано):"
echo "  ./install-service.sh"
echo ""
print_message "Для видалення systemd сервісу:"
echo "  ./uninstall-service.sh"