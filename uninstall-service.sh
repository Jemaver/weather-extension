#!/bin/bash

# Скрипт для видалення Weather Extension systemd сервісу

set -e

# Кольори для виводу
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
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

# Перевіряємо, чи запущено як root
if [[ $EUID -eq 0 ]]; then
   print_error "Цей скрипт не повинен запускатися як root!"
   print_message "Запустіть його звичайним користувачем: ./uninstall-service.sh"
   exit 1
fi

print_message "Видалення Weather Extension systemd сервісу..."

# Зупиняємо сервіс
print_message "Зупинка сервісу..."
if systemctl --user is-active --quiet weather-extension.service; then
    systemctl --user stop weather-extension.service
    print_message "Сервіс зупинено"
else
    print_warning "Сервіс вже зупинено або не запущено"
fi

# Вимікаємо сервіс
print_message "Вимікання автозапуску..."
systemctl --user disable weather-extension.service

# Видаляємо service файл
print_message "Видалення service файлу..."
rm -f ~/.config/systemd/user/weather-extension.service

# Перезавантажуємо systemd
print_message "Перезавантаження systemd..."
systemctl --user daemon-reload

print_message "✅ Weather Extension systemd сервіс успішно видалено!"
print_message "Програма більше не буде запускатися автоматично"
