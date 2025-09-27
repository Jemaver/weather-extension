#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('AppIndicator3', '0.1')

from gi.repository import Gtk, AppIndicator3, GObject
import requests
import json
import threading
import time
import os
import sys
import signal
import logging
import locale

class Localization:
    """Клас для локалізації"""
    
    def __init__(self, language='en'):
        self.language = language
        self.translations = self.load_translations()
    
    def load_translations(self):
        """Завантажуємо переклади"""
        translations = {
            'en': {
                'loading': 'Loading...',
                'refresh': '🔄 Refresh',
                'settings': '⚙️ Settings',
                'change_city': '🏙️ Change City',
                'change_api_key': '🔑 Configure API Key',
                'view_config': '📋 View Configuration',
                'language': '🌐 Language',
                'quit': '❌ Quit',
                'enter_city': 'Enter city name:',
                'api_key_title': 'OpenWeatherMap API Key Configuration',
                'api_key_instructions': '1. Go to <a href="https://openweathermap.org/api">openweathermap.org/api</a>\n2. Register and get a free API key\n3. Paste the key below:',
                'api_key_placeholder': 'Enter your API key...',
                'test_key': '🧪 Test Key',
                'config_title': 'Weather Extension Configuration',
                'current_config': 'Current Configuration:',
                'city': 'City:',
                'api_key': 'API Key:',
                'units': 'Units:',
                'update_interval': 'Update Interval:',
                'config_path': 'Configuration Path:',
                'not_set': 'Not set',
                'error': 'Error',
                'success': 'Success',
                'please_enter_key': 'Please enter an API key',
                'key_works': 'API key works correctly!',
                'key_invalid': 'API key is invalid. Please check the key.',
                'city_changed': 'City changed to:',
                'api_key_updated': 'API key updated',
                'weather_extension_started': 'Weather Extension started successfully',
                'starting_weather_extension': 'Starting Weather Extension...',
                'error_saving_config': 'Error saving configuration:',
                'request_error': 'Request error:',
                'general_error': 'General error:',
                'api_key_not_configured': 'API key not configured',
                'invalid_api_key': 'Invalid or inactive API key',
                'city_not_found': 'City not found',
                'rate_limit_exceeded': 'API rate limit exceeded',
                'data_parsing_error': 'Data parsing error:',
                'no_connection': 'No connection',
                'configure_api_key': 'Configure API key',
                'updating': 'Updating...',
                'error_getting_data': 'Error getting data',
                'updated': 'Updated:',
                'weather_clear': 'weather-clear'
            },
            'uk': {
                'loading': 'Завантаження...',
                'refresh': '🔄 Оновити',
                'settings': '⚙️ Налаштування',
                'change_city': '🏙️ Змінити місто',
                'change_api_key': '🔑 Налаштувати API ключ',
                'view_config': '📋 Переглянути конфігурацію',
                'language': '🌐 Мова',
                'quit': '❌ Вийти',
                'enter_city': 'Введіть назву міста:',
                'api_key_title': 'Налаштування API ключа OpenWeatherMap',
                'api_key_instructions': '1. Перейдіть на <a href="https://openweathermap.org/api">openweathermap.org/api</a>\n2. Зареєструйтеся та отримайте безкоштовний API ключ\n3. Вставте ключ нижче:',
                'api_key_placeholder': 'Введіть ваш API ключ...',
                'test_key': '🧪 Тестувати ключ',
                'config_title': 'Конфігурація Weather Extension',
                'current_config': 'Поточна конфігурація:',
                'city': 'Місто:',
                'api_key': 'API ключ:',
                'units': 'Одиниці вимірювання:',
                'update_interval': 'Інтервал оновлення:',
                'config_path': 'Шлях до конфігурації:',
                'not_set': 'Не встановлено',
                'error': 'Помилка',
                'success': 'Успіх',
                'please_enter_key': 'Будь ласка, введіть API ключ',
                'key_works': 'API ключ працює правильно!',
                'key_invalid': 'API ключ не працює. Перевірте правильність ключа.',
                'city_changed': 'Місто змінено на:',
                'api_key_updated': 'API ключ оновлено',
                'weather_extension_started': 'Weather Extension запущено успішно',
                'starting_weather_extension': 'Запуск Weather Extension...',
                'error_saving_config': 'Помилка збереження конфігурації:',
                'request_error': 'Помилка запиту:',
                'general_error': 'Загальна помилка:',
                'api_key_not_configured': 'API ключ не налаштовано',
                'invalid_api_key': 'API ключ недійсний або неактивний',
                'city_not_found': 'Місто не знайдено',
                'rate_limit_exceeded': 'Перевищено ліміт запитів до API',
                'data_parsing_error': 'Помилка розбору даних:',
                'no_connection': 'Немає з\'єднання',
                'configure_api_key': 'Налаштуйте API ключ',
                'updating': 'Оновлення...',
                'error_getting_data': 'Помилка отримання даних',
                'updated': 'Оновлено:',
                'weather_clear': 'weather-clear'
            }
        }
        return translations.get(self.language, translations['en'])
    
    def get(self, key, **kwargs):
        """Отримуємо переклад"""
        text = self.translations.get(key, key)
        return text.format(**kwargs) if kwargs else text

class WeatherIndicator:
    def __init__(self):
        # Налаштування логування
        self.setup_logging()
        
        self.config_file = os.path.expanduser('~/.config/weather-extension/config.json')
        self.load_config()
        
        # Налаштування локалізації
        self.setup_localization()
        
        # Обробка сигналів для graceful shutdown
        signal.signal(signal.SIGTERM, self.signal_handler)
        signal.signal(signal.SIGINT, self.signal_handler)

        # Створюємо індикатор
        self.indicator = AppIndicator3.Indicator.new(
            "weather-indicator",
            self._("weather_clear"),  # іконка за замовчуванням
            AppIndicator3.IndicatorCategory.APPLICATION_STATUS
        )
        self.indicator.set_status(AppIndicator3.IndicatorStatus.ACTIVE)
        self.indicator.set_label(self._("loading"), "")

        # Створюємо меню
        self.create_menu()

        # Запускаємо оновлення погоди
        self.update_weather()
        GObject.timeout_add_seconds(300, self.update_weather)  # Оновлення кожні 5 хвилин
        
        self.logger.info(self._("weather_extension_started"))

    def setup_localization(self):
        """Налаштування локалізації"""
        # Отримуємо мову з конфігурації або системи
        language = self.config.get('language', self.detect_system_language())
        self.locale = Localization(language)
        
        # Функція для зручного доступу до перекладів
        self._ = self.locale.get
        
        self.logger.info(f"Language set to: {language}")

    def detect_system_language(self):
        """Автоматичне визначення мови системи"""
        try:
            # Отримуємо мову системи
            system_lang = locale.getdefaultlocale()[0]
            if system_lang:
                if system_lang.startswith('uk'):
                    return 'uk'
                elif system_lang.startswith('en'):
                    return 'en'
        except:
            pass
        return 'en'  # За замовчуванням англійська

    def setup_logging(self):
        """Налаштування логування"""
        log_dir = os.path.expanduser('~/.config/weather-extension')
        os.makedirs(log_dir, exist_ok=True)
        
        log_file = os.path.join(log_dir, 'weather-extension.log')
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger(__name__)

    def signal_handler(self, signum, frame):
        """Обробка сигналів для graceful shutdown"""
        self.logger.info(f"Отримано сигнал {signum}, завершуємо роботу...")
        Gtk.main_quit()

    def load_config(self):
        """Завантажуємо конфігурацію"""
        default_config = {
            "api_key": "YOUR_API_KEY_OPENWEATHERMAP",
            "city": "Kyiv",
            "units": "metric",
            "update_interval": 300,
            "language": "en"
        }

        try:
            # Створюємо папку конфігурації якщо не існує
            config_dir = os.path.dirname(self.config_file)
            os.makedirs(config_dir, exist_ok=True)

            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            else:
                self.config = default_config
                self.save_config()
        except:
            self.config = default_config

    def save_config(self):
        """Зберігаємо конфігурацію"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            self.logger.error(f"Помилка збереження конфігурації: {e}")

    def create_menu(self):
        """Створюємо контекстне меню"""
        menu = Gtk.Menu()

        # Пункт оновлення
        refresh_item = Gtk.MenuItem(label=self._("refresh"))
        refresh_item.connect("activate", self.manual_update)
        menu.append(refresh_item)

        # Розділювач
        menu.append(Gtk.SeparatorMenuItem())

        # Налаштування
        settings_submenu = Gtk.Menu()
        settings_item = Gtk.MenuItem(label=self._("settings"))
        settings_item.set_submenu(settings_submenu)

        # Налаштування міста
        city_item = Gtk.MenuItem(label=self._("change_city"))
        city_item.connect("activate", self.change_city)
        settings_submenu.append(city_item)

        # Налаштування API ключа
        api_item = Gtk.MenuItem(label=self._("change_api_key"))
        api_item.connect("activate", self.change_api_key)
        settings_submenu.append(api_item)

        # Розділювач в підменю
        settings_submenu.append(Gtk.SeparatorMenuItem())

        # Вибор мови
        language_submenu = Gtk.Menu()
        language_item = Gtk.MenuItem(label=self._("language"))
        language_item.set_submenu(language_submenu)

        # Англійська мова
        en_item = Gtk.MenuItem(label="🇺🇸 English")
        en_item.connect("activate", self.change_language, 'en')
        language_submenu.append(en_item)

        # Українська мова
        uk_item = Gtk.MenuItem(label="🇺🇦 Українська")
        uk_item.connect("activate", self.change_language, 'uk')
        language_submenu.append(uk_item)

        settings_submenu.append(language_item)

        # Розділювач в підменю
        settings_submenu.append(Gtk.SeparatorMenuItem())

        # Переглянути конфігурацію
        config_item = Gtk.MenuItem(label=self._("view_config"))
        config_item.connect("activate", self.view_config)
        settings_submenu.append(config_item)

        menu.append(settings_item)

        # Розділювач
        menu.append(Gtk.SeparatorMenuItem())

        # Вихід
        quit_item = Gtk.MenuItem(label=self._("quit"))
        quit_item.connect("activate", self.quit_app)
        menu.append(quit_item)

        menu.show_all()
        self.indicator.set_menu(menu)

    def get_weather_data(self):
        """Отримуємо дані про погоду з API"""
        try:
            # Перевіряємо наявність API ключа
            if not self.config.get('api_key') or self.config.get('api_key') == 'YOUR_API_KEY_OPENWEATHERMAP':
                self.logger.warning(self._("api_key_not_configured"))
                return None

            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': self.config['city'],
                'appid': self.config['api_key'],
                'units': self.config['units'],
                'lang': 'en' if self.config.get('language', 'en') == 'en' else 'ua'
            }

            response = requests.get(url, params=params, timeout=10)
            
            # Обробляємо різні типи помилок
            if response.status_code == 401:
                self.logger.error(self._("invalid_api_key"))
                return None
            elif response.status_code == 404:
                self.logger.error(f"{self._('city_not_found')}: '{self.config['city']}'")
                return None
            elif response.status_code == 429:
                self.logger.error(self._("rate_limit_exceeded"))
                return None
            
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            self.logger.error(f"{self._('request_error')} {e}")
            return None
        except Exception as e:
            self.logger.error(f"{self._('general_error')} {e}")
            return None

    def update_weather(self):
        """Оновлюємо інформацію про погоду"""
        def fetch_weather():
            weather_data = self.get_weather_data()
            GObject.idle_add(self.update_display, weather_data)

        # Запускаємо в окремому потоці
        thread = threading.Thread(target=fetch_weather)
        thread.daemon = True
        thread.start()

        return True  # Для GObject.timeout_add_seconds

    def update_display(self, weather_data):
        """Оновлюємо відображення в статус-барі"""
        if weather_data:
            try:
                temp = int(weather_data['main']['temp'])
                city = weather_data['name']
                description = weather_data['weather'][0]['description']

                # Форматуємо текст для статус-бару
                label = f"{temp}°C"
                detailed_label = f"{city}: {temp}°C, {description}"

                self.indicator.set_label(label, detailed_label)
                self.logger.info(f"{self._('updated')} {detailed_label}")

            except KeyError as e:
                self.logger.error(f"{self._('data_parsing_error')} {e}")
                self.indicator.set_label(self._("error"), self._("error_getting_data"))
        else:
            # Перевіряємо, чи API ключ встановлено
            if not self.config.get('api_key') or self.config.get('api_key') == 'YOUR_API_KEY_OPENWEATHERMAP':
                self.indicator.set_label("API?", self._("configure_api_key"))
            else:
                self.indicator.set_label("N/A", self._("no_connection"))

    def change_language(self, widget, language):
        """Зміна мови інтерфейсу"""
        if language != self.config.get('language', 'en'):
            self.config['language'] = language
            self.save_config()
            self.locale = Localization(language)
            self._ = self.locale.get
            
            # Оновлюємо меню
            self.create_menu()
            
            # Оновлюємо відображення
            self.update_weather()
            
            self.logger.info(f"Language changed to: {language}")
            self.show_message(self._("success"), f"Language changed to {language}")

    def manual_update(self, widget):
        """Ручне оновлення погоди"""
        self.indicator.set_label(self._("updating"), "")
        self.update_weather()

    def change_city(self, widget):
        """Діалог зміни міста"""
        dialog = Gtk.MessageDialog(
            transient_for=None,
            flags=0,
            message_type=Gtk.MessageType.QUESTION,
            buttons=Gtk.ButtonsType.OK_CANCEL,
            text=self._("enter_city")
        )

        entry = Gtk.Entry()
        entry.set_text(self.config.get('city', ''))
        dialog.vbox.pack_end(entry, False, False, 0)
        dialog.show_all()

        response = dialog.run()
        if response == Gtk.ResponseType.OK:
            new_city = entry.get_text().strip()
            if new_city:
                self.config['city'] = new_city
                self.save_config()
                self.update_weather()
                self.logger.info(f"{self._('city_changed')} {new_city}")

        dialog.destroy()

    def change_api_key(self, widget):
        """Діалог зміни API ключа"""
        dialog = Gtk.Dialog(
            title=self._("api_key_title"),
            transient_for=None,
            flags=0
        )
        dialog.add_buttons(
            Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
            Gtk.STOCK_OK, Gtk.ResponseType.OK
        )

        # Створюємо контент
        content_area = dialog.get_content_area()
        
        # Заголовок
        title_label = Gtk.Label()
        title_label.set_markup(f"<b>{self._('api_key_title')}</b>")
        title_label.set_margin_bottom(10)
        content_area.pack_start(title_label, False, False, 0)

        # Інструкції
        info_label = Gtk.Label()
        info_label.set_markup(self._("api_key_instructions"))
        info_label.set_line_wrap(True)
        info_label.set_margin_bottom(10)
        content_area.pack_start(info_label, False, False, 0)

        # Поле введення
        entry = Gtk.Entry()
        entry.set_text(self.config.get('api_key', ''))
        entry.set_placeholder_text(self._("api_key_placeholder"))
        entry.set_margin_bottom(10)
        content_area.pack_start(entry, False, False, 0)

        # Кнопка тестування
        test_button = Gtk.Button(label=self._("test_key"))
        test_button.connect("clicked", self.test_api_key, entry, dialog)
        content_area.pack_start(test_button, False, False, 0)

        dialog.show_all()

        response = dialog.run()
        if response == Gtk.ResponseType.OK:
            new_api_key = entry.get_text().strip()
            if new_api_key and new_api_key != "YOUR_API_KEY_OPENWEATHERMAP":
                self.config['api_key'] = new_api_key
                self.save_config()
                self.update_weather()
                self.logger.info(self._("api_key_updated"))

        dialog.destroy()

    def test_api_key(self, widget, entry, dialog):
        """Тестування API ключа"""
        api_key = entry.get_text().strip()
        if not api_key or api_key == "YOUR_API_KEY_OPENWEATHERMAP":
            self.show_message(self._("error"), self._("please_enter_key"), Gtk.MessageType.ERROR)
            return

        # Тимчасово зберігаємо старий ключ
        old_key = self.config['api_key']
        self.config['api_key'] = api_key

        # Тестуємо ключ
        test_data = self.get_weather_data()
        
        if test_data:
            self.show_message(self._("success"), self._("key_works"), Gtk.MessageType.INFO)
        else:
            self.show_message(self._("error"), self._("key_invalid"), Gtk.MessageType.ERROR)
            # Повертаємо старий ключ
            self.config['api_key'] = old_key

    def view_config(self, widget):
        """Перегляд поточної конфігурації"""
        api_key_status = '*' * 20 if (self.config.get('api_key') and 
                                    self.config.get('api_key') != 'YOUR_API_KEY_OPENWEATHERMAP') else self._("not_set")
        
        config_text = f"""<b>{self._('current_config')}</b>

🏙️ <b>{self._('city')}</b> {self.config.get('city', self._('not_set'))}
🔑 <b>{self._('api_key')}</b> {api_key_status}
🌡️ <b>{self._('units')}</b> {self.config.get('units', 'metric')}
⏱️ <b>{self._('update_interval')}</b> {self.config.get('update_interval', 300)} seconds
🌐 <b>Language:</b> {self.config.get('language', 'en')}

<b>{self._('config_path')}</b>
{self.config_file}"""

        dialog = Gtk.MessageDialog(
            transient_for=None,
            flags=0,
            message_type=Gtk.MessageType.INFO,
            buttons=Gtk.ButtonsType.OK,
            text=self._("config_title")
        )
        dialog.set_markup(config_text)
        dialog.run()
        dialog.destroy()

    def show_message(self, title, message, message_type=Gtk.MessageType.INFO):
        """Показ повідомлення користувачу"""
        dialog = Gtk.MessageDialog(
            transient_for=None,
            flags=0,
            message_type=message_type,
            buttons=Gtk.ButtonsType.OK,
            text=title
        )
        dialog.format_secondary_text(message)
        dialog.run()
        dialog.destroy()

    def quit_app(self, widget):
        """Вихід з програми"""
        Gtk.main_quit()

def main():
    # Перевіряємо наявність необхідних бібліотек
    try:
        # Налаштування логування для main
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(os.path.expanduser('~/.config/weather-extension/weather-extension.log')),
                logging.StreamHandler(sys.stdout)
            ]
        )
        logger = logging.getLogger(__name__)
        
        logger.info("Starting Weather Extension...")
        indicator = WeatherIndicator()
        Gtk.main()
    except Exception as e:
        error_msg = f"Startup error: {e}"
        print(error_msg)
        print("Make sure the required libraries are installed:")
        print("sudo apt install python3-gi python3-requests gir1.2-appindicator3-0.1")
        
        # Записуємо помилку в лог
        try:
            log_file = os.path.expanduser('~/.config/weather-extension/weather-extension.log')
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - ERROR - {error_msg}\n")
        except:
            pass

if __name__ == "__main__":
    main()