
class WeatherStation:
    def __init__(self):
        self.observers = []
        self.temperature = 0

    def subscribe(self, observer):
        self.observers.append(observer)

    def notify_all(self):
        for obs in self.observers:
            obs.update(self.temperature)

    def set_temperature(self, temp):
        self.temperature = temp
        self.notify_all()


class Device:
    def __init__(self, name):
        self.name = name

    def update(self, temp):
        print(f"{self.name} muestra temperatura: {temp}°C")


station = WeatherStation()
station.subscribe(Device("Teléfono"))
station.subscribe(Device("Pantalla LED"))

station.set_temperature(25)
station.set_temperature(30)
