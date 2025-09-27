const { GObject, St, GLib, Gio } = imports.gi;
const Main = imports.ui.main;
const PanelMenu = imports.ui.panelMenu;
const PopupMenu = imports.ui.popupMenu;
const Me = imports.misc.extensionUtils.getCurrentExtension();
const Gettext = imports.gettext.domain(Me.metadata['gettext-domain']);
const _ = Gettext.gettext;

// Import our Python weather app
const { spawn } = imports.misc.util;

let weatherIndicator;

function init() {
    // Initialize translations
    imports.gettext.bindtextdomain(Me.metadata['gettext-domain'], Me.metadata['localedir']);
}

function enable() {
    weatherIndicator = new WeatherIndicator();
    Main.panel.addToStatusArea('weather-indicator', weatherIndicator);
}

function disable() {
    if (weatherIndicator) {
        weatherIndicator.destroy();
        weatherIndicator = null;
    }
}

const WeatherIndicator = GObject.registerClass(
    class WeatherIndicator extends PanelMenu.Button {
        _init() {
            super._init(0.0, _("Weather Extension"));
            
            this._weatherData = null;
            this._updateInterval = null;
            
            // Create the icon
            this._icon = new St.Icon({
                icon_name: 'weather-clear-symbolic',
                style_class: 'system-status-icon'
            });
            
            // Create the label
            this._label = new St.Label({
                text: _("Loading..."),
                y_align: Clutter.ActorAlign.CENTER
            });
            
            // Add to button
            this.add_child(this._icon);
            this.add_child(this._label);
            
            // Create menu
            this._createMenu();
            
            // Start weather updates
            this._updateWeather();
            this._updateInterval = GLib.timeout_add_seconds(
                GLib.PRIORITY_DEFAULT,
                300, // 5 minutes
                () => {
                    this._updateWeather();
                    return GLib.SOURCE_CONTINUE;
                }
            );
        }
        
        _createMenu() {
            // Refresh item
            const refreshItem = new PopupMenu.PopupMenuItem(_("Refresh"));
            refreshItem.connect('activate', () => this._updateWeather());
            this.menu.addMenuItem(refreshItem);
            
            this.menu.addMenuItem(new PopupMenu.PopupSeparatorMenuItem());
            
            // Settings submenu
            const settingsItem = new PopupMenu.PopupSubMenuMenuItem(_("Settings"));
            
            // Change city
            const cityItem = new PopupMenu.PopupMenuItem(_("Change City"));
            cityItem.connect('activate', () => this._changeCity());
            settingsItem.menu.addMenuItem(cityItem);
            
            // Configure API key
            const apiItem = new PopupMenu.PopupMenuItem(_("Configure API Key"));
            apiItem.connect('activate', () => this._configureApiKey());
            settingsItem.menu.addMenuItem(apiItem);
            
            // Language submenu
            const languageItem = new PopupMenu.PopupSubMenuMenuItem(_("Language"));
            
            const enItem = new PopupMenu.PopupMenuItem("🇺🇸 English");
            enItem.connect('activate', () => this._changeLanguage('en'));
            languageItem.menu.addMenuItem(enItem);
            
            const ukItem = new PopupMenu.PopupMenuItem("🇺🇦 Українська");
            ukItem.connect('activate', () => this._changeLanguage('uk'));
            languageItem.menu.addMenuItem(ukItem);
            
            settingsItem.menu.addMenuItem(languageItem);
            settingsItem.menu.addMenuItem(new PopupMenu.PopupSeparatorMenuItem());
            
            // View configuration
            const configItem = new PopupMenu.PopupMenuItem(_("View Configuration"));
            configItem.connect('activate', () => this._viewConfig());
            settingsItem.menu.addMenuItem(configItem);
            
            this.menu.addMenuItem(settingsItem);
            this.menu.addMenuItem(new PopupMenu.PopupSeparatorMenuItem());
            
            // Quit
            const quitItem = new PopupMenu.PopupMenuItem(_("Quit"));
            quitItem.connect('activate', () => this._quit());
            this.menu.addMenuItem(quitItem);
        }
        
        _updateWeather() {
            // This would call the Python weather app
            // For now, we'll show a placeholder
            this._label.text = "25°C";
        }
        
        _changeCity() {
            // Open city change dialog
            this._showMessage(_("Change City"), _("City change functionality"));
        }
        
        _configureApiKey() {
            // Open API key configuration
            this._showMessage(_("Configure API Key"), _("API key configuration"));
        }
        
        _changeLanguage(lang) {
            // Change language
            this._showMessage(_("Language Changed"), `Language changed to ${lang}`);
        }
        
        _viewConfig() {
            // Show configuration
            this._showMessage(_("Configuration"), _("Current configuration"));
        }
        
        _quit() {
            // Quit the extension
            this.destroy();
        }
        
        _showMessage(title, message) {
            // Simple message display
            Main.notify(title, message);
        }
        
        destroy() {
            if (this._updateInterval) {
                GLib.Source.remove(this._updateInterval);
                this._updateInterval = null;
            }
            super.destroy();
        }
    }
);
