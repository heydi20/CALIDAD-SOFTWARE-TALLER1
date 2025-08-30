import java.util.*;

// Observer
interface StockObserver {
    void update(String stock, double price);
}

// Subject
class StockMarket {
    private List<StockObserver> observers = new ArrayList<>();

    public void subscribe(StockObserver o) {
        observers.add(o);
    }

    public void notifyObservers(String stock, double price) {
        for (StockObserver o : observers) {
            o.update(stock, price);
        }
    }
}

// Observador concreto
class Investor implements StockObserver {
    private String name;

    public Investor(String name) {
        this.name = name;
    }

    public void update(String stock, double price) {
        System.out.println(name + " recibió actualización: " + stock + " ahora vale $" + price);
    }
}

// MAIN
public class MainObserver2 {
    public static void main(String[] args) {
        StockMarket market = new StockMarket();
        market.subscribe(new Investor("Lucía"));
        market.subscribe(new Investor("Pedro"));

        market.notifyObservers("AAPL", 150.75);
        market.notifyObservers("TSLA", 720.10);
    }
}
