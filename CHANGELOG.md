# Changelog - Weather Extension

## Версія 2.0 - Покращення для запуску без терміналу

### Нові можливості

#### 🚀 Systemd Service
- Додано підтримку systemd сервісу для стабільного запуску
- Автоматичний перезапуск при збоях
- Логування через journalctl
- Graceful shutdown при завершенні роботи

#### 📝 Покращене логування
- Додано детальне логування всіх операцій
- Логи зберігаються в `~/.config/weather-extension/weather-extension.log`
- Різні рівні логування (INFO, ERROR, WARNING)

#### ⚙️ Скрипти встановлення
- `install.sh` - базове встановлення з покращеним інтерфейсом
- `install-service.sh` - встановлення як systemd сервіс
- `uninstall-service.sh` - видалення systemd сервісу
- `test-run.sh` - швидке тестування програми

#### 🔧 Покращення стабільності
- Обробка сигналів SIGTERM та SIGINT
- Краща обробка помилок
- Автоматичне створення директорій
- Перевірка залежностей

### Зміни в коді

#### Python код (`weather_app.py`)
- Додано імпорти: `sys`, `signal`, `logging`
- Додано метод `setup_logging()` для налаштування логування
- Додано метод `signal_handler()` для обробки сигналів
- Замінено всі `print()` на `logger.info()`/`logger.error()`
- Покращено функцію `main()` з кращою обробкою помилок

#### Desktop файл (`weather-extension.desktop`)
- Видалено `nohup` та `> /dev/null 2>&1 &`
- Додано `X-GNOME-Autostart-Delay=10`
- Спрощено команду запуску

#### Нові файли
- `weather-extension.service` - systemd service файл
- `install-service.sh` - скрипт встановлення сервісу
- `uninstall-service.sh` - скрипт видалення сервісу
- `test-run.sh` - скрипт тестування
- `README.md` - детальна документація
- `CHANGELOG.md` - цей файл

### Як використовувати

#### Варіант 1: Desktop автозапуск (простий)
```bash
./install.sh
# Перезавантажте систему
```

#### Варіант 2: Systemd сервіс (рекомендовано)
```bash
./install.sh
./install-service.sh
```

#### Тестування
```bash
./test-run.sh
```

### Керування сервісом

```bash
# Статус
systemctl --user status weather-extension.service

# Перезапуск
systemctl --user restart weather-extension.service

# Зупинка
systemctl --user stop weather-extension.service

# Логи
journalctl --user -u weather-extension.service -f

# Видалення
./uninstall-service.sh
```

### Переваги нової версії

1. **Стабільність**: Програма не закривається при закритті терміналу
2. **Надійність**: Автоматичний перезапуск при збоях
3. **Моніторинг**: Детальні логи для діагностики
4. **Зручність**: Прості скрипти для встановлення/видалення
5. **Гнучкість**: Два варіанти запуску (desktop + systemd)

### Вимоги

- Ubuntu 18.04+ (або інші дистрибутиви з systemd)
- Python 3.6+
- GTK3 та AppIndicator3
- Інтернет з'єднання
