// Singleton: Gestor de Recursos Multimedia
class MediaManager {
    private static MediaManager instance;
    private int totalImages;
    private int totalVideos;

    // Constructor privado
    private MediaManager() {
        totalImages = 0;
        totalVideos = 0;
    }

    // Punto de acceso único
    public static MediaManager getInstance() {
        if (instance == null) {
            instance = new MediaManager();
        }
        return instance;
    }

    public void addImage() {
        totalImages++;
        System.out.println("Imagen agregada. Total imágenes: " + totalImages);
    }

    public void addVideo() {
        totalVideos++;
        System.out.println("Video agregado. Total videos: " + totalVideos);
    }

    public void showSummary() {
        System.out.println("Resumen Multimedia: " + totalImages + " imágenes, " + totalVideos + " videos.");
    }
}

// MAIN
public class MainSingleton2 {
    public static void main(String[] args) {
        MediaManager manager1 = MediaManager.getInstance();
        MediaManager manager2 = MediaManager.getInstance();

        manager1.addImage();
        manager1.addVideo();
        manager2.addImage();

        manager1.showSummary(); // Verás que los cambios afectan a ambas referencias
        System.out.println("¿Es la misma instancia? " + (manager1 == manager2));
    }
}
