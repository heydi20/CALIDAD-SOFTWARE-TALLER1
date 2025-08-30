class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance.logs = []
        return cls._instance

    def add_log(self, message):
        self.logs.append(message)

    def show_logs(self):
        for log in self.logs:
            print("📄", log)

l1 = Logger()
l2 = Logger()

l1.add_log("Se inició el sistema")
l2.add_log("Error en el módulo X")

l1.show_logs()
print("¿Es la misma instancia?", l1 is l2)
