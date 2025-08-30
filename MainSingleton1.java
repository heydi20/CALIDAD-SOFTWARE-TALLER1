// Singleton: Gestor de Configuración
class ConfigManager {
    private static ConfigManager instance;
    private String setting;

    // Constructor privado
    private ConfigManager() {
        setting = "Modo oscuro activado";
    }

    // Punto de acceso único
    public static ConfigManager getInstance() {
        if (instance == null) {
            instance = new ConfigManager();
        }
        return instance;
    }

    public String getSetting() {
        return setting;
    }

    public void setSetting(String s) {
        setting = s;
    }
}

// MAIN
public class MainSingleton1 {
    public static void main(String[] args) {
        ConfigManager c1 = ConfigManager.getInstance();
        ConfigManager c2 = ConfigManager.getInstance();

        System.out.println(c1.getSetting());
        c2.setSetting("Modo claro activado");
        System.out.println(c1.getSetting()); // cambia en ambos
    }
}
