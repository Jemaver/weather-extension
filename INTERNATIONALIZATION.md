# Internationalization (i18n) - Weather Extension

## 🌐 Multi-language Support

Weather Extension now supports multiple languages with automatic system language detection and easy language switching through the status bar menu.

### Supported Languages

#### 🇺🇸 English (Default)
- Complete interface in English
- English weather descriptions from OpenWeatherMap API
- Default language for international users

#### 🇺🇦 Українська (Ukrainian)
- Full Ukrainian translation
- Ukrainian weather descriptions from OpenWeatherMap API
- Native language support for Ukrainian users

### Language Features

#### 🔄 Automatic Language Detection
- Detects system language on first run
- Falls back to English if system language is not supported
- Saves language preference in configuration

#### 🎯 Easy Language Switching
- Access through status bar menu: **Settings** → **Language**
- Instant language change without restart
- Menu updates immediately after language change

#### 📱 Localized Interface
- All menu items translated
- Dialog boxes in selected language
- Error messages and notifications localized
- Configuration display in selected language

### How to Use

#### Changing Language
1. **Right-click** on weather icon in status bar
2. Select **⚙️ Settings** → **🌐 Language**
3. Choose your preferred language:
   - **🇺🇸 English** - for English interface
   - **🇺🇦 Українська** - for Ukrainian interface
4. Language changes immediately!

#### Language Detection
- **First run**: Automatically detects system language
- **System language**: English → English interface
- **System language**: Ukrainian → Ukrainian interface
- **Other languages**: Falls back to English

### Technical Implementation

#### Localization System
```python
class Localization:
    def __init__(self, language='en'):
        self.language = language
        self.translations = self.load_translations()
    
    def get(self, key, **kwargs):
        """Get translated text"""
        text = self.translations.get(key, key)
        return text.format(**kwargs) if kwargs else text
```

#### Language Configuration
```json
{
  "api_key": "YOUR_API_KEY_OPENWEATHERMAP",
  "city": "Kyiv",
  "units": "metric",
  "update_interval": 300,
  "language": "en"
}
```

#### API Language Support
- **English**: `lang=en` parameter for English weather descriptions
- **Ukrainian**: `lang=ua` parameter for Ukrainian weather descriptions
- **Automatic**: Language parameter matches interface language

### Translation Keys

#### Menu Items
- `refresh` - Refresh button
- `settings` - Settings menu
- `change_city` - Change city option
- `change_api_key` - Configure API key option
- `view_config` - View configuration option
- `language` - Language selection
- `quit` - Quit application

#### Dialog Messages
- `enter_city` - City input prompt
- `api_key_title` - API key dialog title
- `api_key_instructions` - API key setup instructions
- `test_key` - Test API key button
- `config_title` - Configuration dialog title

#### Status Messages
- `loading` - Loading indicator
- `updating` - Update in progress
- `no_connection` - No internet connection
- `configure_api_key` - API key not configured
- `error_getting_data` - Data retrieval error

#### Error Messages
- `api_key_not_configured` - API key not set
- `invalid_api_key` - Invalid API key
- `city_not_found` - City not found
- `rate_limit_exceeded` - API rate limit exceeded
- `data_parsing_error` - Data parsing error

### Adding New Languages

#### 1. Add Language to Localization Class
```python
translations = {
    'en': { ... },
    'uk': { ... },
    'de': {  # German example
        'loading': 'Laden...',
        'refresh': '🔄 Aktualisieren',
        # ... add all translation keys
    }
}
```

#### 2. Add Language Detection
```python
def detect_system_language(self):
    system_lang = locale.getdefaultlocale()[0]
    if system_lang:
        if system_lang.startswith('de'):
            return 'de'
        # ... add other language checks
    return 'en'
```

#### 3. Add Menu Item
```python
# German language option
de_item = Gtk.MenuItem(label="🇩🇪 Deutsch")
de_item.connect("activate", self.change_language, 'de')
language_submenu.append(de_item)
```

#### 4. Update API Language Support
```python
params = {
    'q': self.config['city'],
    'appid': self.config['api_key'],
    'units': self.config['units'],
    'lang': 'de' if self.config.get('language', 'en') == 'de' else 'en'
}
```

### Configuration

#### Language Setting
- **File**: `~/.config/weather-extension/config.json`
- **Key**: `"language"`
- **Values**: `"en"`, `"uk"`
- **Default**: `"en"`

#### System Language Detection
- **Method**: `locale.getdefaultlocale()`
- **Fallback**: English if detection fails
- **Override**: Manual selection through menu

### Benefits

#### 🌍 International Accessibility
- Native language support for users worldwide
- Reduced language barriers
- Better user experience for non-English speakers

#### 🔧 Easy Maintenance
- Centralized translation system
- Simple key-value translation pairs
- Easy to add new languages

#### 🚀 Instant Switching
- No restart required
- Immediate interface update
- Persistent language preference

### Future Enhancements

#### Planned Features
- **More Languages**: German, French, Spanish, Russian
- **RTL Support**: Arabic, Hebrew language support
- **Regional Variants**: en-US, en-GB, pt-BR, etc.
- **Custom Translations**: User-defined translations
- **Language Packs**: Separate translation files

#### Community Contributions
- **Translation Help**: Community can contribute translations
- **Language Testing**: Native speaker validation
- **Cultural Adaptation**: Region-specific weather terms

### Troubleshooting

#### Language Not Changing
1. Check configuration file: `~/.config/weather-extension/config.json`
2. Verify language value: `"language": "uk"`
3. Restart service: `systemctl --user restart weather-extension.service`

#### Missing Translations
1. Check if language is supported
2. Verify translation keys exist
3. Check logs for missing key warnings

#### System Language Detection Issues
1. Check system locale: `locale`
2. Verify Python locale support
3. Manual language selection through menu

### Examples

#### English Interface
```
🔄 Refresh
⚙️ Settings
  🏙️ Change City
  🔑 Configure API Key
  🌐 Language
    🇺🇸 English
    🇺🇦 Українська
  📋 View Configuration
❌ Quit
```

#### Ukrainian Interface
```
🔄 Оновити
⚙️ Налаштування
  🏙️ Змінити місто
  🔑 Налаштувати API ключ
  🌐 Мова
    🇺🇸 English
    🇺🇦 Українська
  📋 Переглянути конфігурацію
❌ Вийти
```

Weather Extension now speaks your language! 🌐✨
