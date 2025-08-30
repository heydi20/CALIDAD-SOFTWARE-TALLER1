// Interfaz objetivo
interface MusicPlayer {
    void play(String filename);
}

// Clase existente que reproduce solo MP3
class MP3Player {
    public void playMP3(String file) {
        System.out.println("🎵 Reproduciendo archivo MP3: " + file);
    }
}

// Adaptador que convierte MP3Player a MusicPlayer
class MP3Adapter implements MusicPlayer {
    private MP3Player player;

    public MP3Adapter(MP3Player player) {
        this.player = player;
    }

    @Override
    public void play(String filename) {
        player.playMP3(filename);
    }
}

// MAIN
public class MainAdapter1 {
    public static void main(String[] args) {
        MusicPlayer player = new MP3Adapter(new MP3Player());
        player.play("cancion_favorita.mp3");
    }
}
