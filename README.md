# Weather Extension

Показує поточну погоду в статус-барі Ubuntu з можливістю автозапуску.

## Особливості

- 🌤️ Показує температуру та опис погоди в статус-барі
- 🔄 Автоматичне оновлення кожні 5 хвилин
- 🏙️ Можливість зміни міста через контекстне меню
- 🔑 Налаштування API ключа через інтерфейс
- 🌐 Багатомовна підтримка (English/Українська)
- 🚀 Автозапуск при вході в систему
- 📝 Логування роботи програми
- ⚙️ Налаштування через конфігураційний файл

## Встановлення

### Швидке встановлення

```bash
# Клонуйте репозиторій
git clone <repository-url>
cd weather-extension

# Запустіть скрипт встановлення
chmod +x install.sh
./install.sh
```

### Встановлення як systemd сервіс (рекомендовано)

```bash
# Після базового встановлення
chmod +x install-service.sh
./install-service.sh
```

## Налаштування

### API ключ
1. Отримайте API ключ на [OpenWeatherMap](https://openweathermap.org/api)
2. Клікніть на іконку погоди в статус-барі
3. Виберіть **⚙️ Settings** → **🔑 Configure API Key**
4. Введіть API ключ та протестуйте його

### Мова інтерфейсу
1. Клікніть на іконку погоди в статус-барі
2. Виберіть **⚙️ Settings** → **🌐 Language**
3. Оберіть мову:
   - **🇺🇸 English** - англійська мова
   - **🇺🇦 Українська** - українська мова

### Конфігураційний файл
```json
{
  "api_key": "YOUR_API_KEY_OPENWEATHERMAP",
  "city": "Kyiv",
  "units": "metric",
  "update_interval": 300,
  "language": "en"
}
```

## Варіанти запуску

### 1. Ручний запуск
```bash
python3 ~/.local/bin/weather_app.py
```

### 2. Автозапуск через desktop файл
Програма автоматично запуститься при вході в систему.

### 3. Systemd сервіс (рекомендовано)
```bash
# Встановлення сервісу
./install-service.sh

# Керування сервісом
systemctl --user status weather-extension.service
systemctl --user restart weather-extension.service
systemctl --user stop weather-extension.service
```

## Керування сервісом

```bash
# Перевірити статус
systemctl --user status weather-extension.service

# Перезапустити
systemctl --user restart weather-extension.service

# Зупинити
systemctl --user stop weather-extension.service

# Переглянути логи
journalctl --user -u weather-extension.service -f

# Видалити сервіс
./uninstall-service.sh
```

## Логи

Логи зберігаються в `~/.config/weather-extension/weather-extension.log`

## Видалення

### Видалення systemd сервісу
```bash
./uninstall-service.sh
```

### Повне видалення
```bash
# Видаліть файли
rm -rf ~/.local/bin/weather_app.py
rm -rf ~/.config/weather-extension/
rm -rf ~/.config/autostart/weather-extension.desktop

# Видаліть systemd сервіс (якщо встановлено)
./uninstall-service.sh
```

## Залежності

- `python3-gi` - Python bindings для GTK
- `python3-requests` - HTTP бібліотека
- `gir1.2-appindicator3-0.1` - AppIndicator3 для статус-бару
- `gir1.2-gtk-3.0` - GTK3 бібліотеки

## Вимоги

- Ubuntu 18.04+ (або інші дистрибутиви з GNOME)
- Python 3.6+
- Інтернет з'єднання для отримання даних про погоду

## Усунення проблем

### Програма не запускається
1. Перевірте, чи встановлені всі залежності
2. Перегляньте логи: `journalctl --user -u weather-extension.service`
3. Перевірте конфігурацію в `~/.config/weather-extension/config.json`

### Не показується в статус-барі
1. Перевірте, чи встановлений `gir1.2-appindicator3-0.1`
2. Перезапустіть програму
3. Перевірте логи на наявність помилок

### Помилки API
1. Перевірте правильність API ключа
2. Перевірте назву міста
3. Переконайтеся, що є інтернет з'єднання
