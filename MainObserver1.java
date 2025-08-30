import java.util.*;

// Interfaz Observer
interface Observer {
    void update(String news);
}

// Interfaz Subject
interface Subject {
    void subscribe(Observer o);
    void unsubscribe(Observer o);
    void notifyObservers(String news);
}

// Implementación concreta de Subject
class NewsAgency implements Subject {
    private List<Observer> observers = new ArrayList<>();

    public void subscribe(Observer o) {
        observers.add(o);
    }

    public void unsubscribe(Observer o) {
        observers.remove(o);
    }

    public void notifyObservers(String news) {
        for (Observer o : observers) {
            o.update(news);
        }
    }
}

// Observador concreto
class User implements Observer {
    private String name;

    public User(String name) {
        this.name = name;
    }

    public void update(String news) {
        System.out.println(name + " recibió noticia: " + news);
    }
}

// MAIN
public class MainObserver1 {
    public static void main(String[] args) {
        NewsAgency agency = new NewsAgency();
        User u1 = new User("Ana");
        User u2 = new User("Carlos");

        agency.subscribe(u1);
        agency.subscribe(u2);

        agency.notifyObservers("Nueva noticia: Eclipse solar este viernes 🌑");
    }
}
