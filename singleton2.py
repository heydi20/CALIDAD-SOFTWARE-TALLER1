class AppConfig:
    _instance = None

    def __new__(cls, theme="Light", language="ES"):
        if cls._instance is None:
            cls._instance = super(AppConfig, cls).__new__(cls)
            cls._instance.theme = theme
            cls._instance.language = language
        return cls._instance

    def set_theme(self, theme):
        self.theme = theme

    def set_language(self, language):
        self.language = language

    def show_config(self):
        print(f" Configuración: Tema = {self.theme}, Idioma = {self.language}")



config1 = AppConfig(theme="Dark", language="EN")
config1.show_config()

config2 = AppConfig()
config2.set_theme("Blue")
config2.show_config()


