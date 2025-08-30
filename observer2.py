class YouTubeChannel:
    def __init__(self, name):
        self.name = name
        self.subscribers = []

    def subscribe(self, user):
        self.subscribers.append(user)

    def notify_all(self, video):
        for user in self.subscribers:
            user.update(self.name, video)

class Subscriber:
    def __init__(self, username):
        self.username = username

    def update(self, channel, video):
        print(f"{self.username} recibió notificación: {channel} subió {video}")


channel = YouTubeChannel("TechNews")
channel.subscribe(Subscriber("Ana"))
channel.subscribe(Subscriber("Luis"))

channel.notify_all("Review del nuevo iPhone")
