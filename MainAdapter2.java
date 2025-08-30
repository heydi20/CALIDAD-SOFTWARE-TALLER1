// Interfaz objetivo
interface PaymentProcessor {
    void processPayment(double amount);
}

// Clase externa (no modificable)
class PayPalService {
    public void makePayment(double money) {
        System.out.println("💳 Pago procesado con PayPal: $" + money);
    }
}

// Adaptador
class PayPalAdapter implements PaymentProcessor {
    private PayPalService service;

    public PayPalAdapter(PayPalService service) {
        this.service = service;
    }

    @Override
    public void processPayment(double amount) {
        service.makePayment(amount);
    }
}

// MAIN
public class MainAdapter2 {
    public static void main(String[] args) {
        PaymentProcessor processor = new PayPalAdapter(new PayPalService());
        processor.processPayment(120.50);
    }
}
