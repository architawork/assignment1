#OOPS: Pub-Sub System
# 1. The Pub-Sub system should allow publishers to publish messages to specific topics.
# 2. Subscribers should be able to subscribe to topics of interest and receive messages published to those topics.
# 3. The system should support multiple publishers and subscribers.
# 4. Messages should be delivered to all subscribers of a topic in real-time.
# 5. The system should handle concurrent access and ensure thread safety.
# 6. The Pub-Sub system should be scalable and efficient in terms of message delivery.

import threading


class Subscriber:
    def __init__(self, name):
        self.name = name

    def receive(self, topic, message):
        print(f"{self.name} received on '{topic}': {message}")


class Publisher:
    def __init__(self, name, pubsub_system):
        self.name = name
        self.pubsub_system = pubsub_system

    def publish(self, topic, message):
        print(f"{self.name} publishing to '{topic}': {message}")
        self.pubsub_system.notify_subscribers(topic, message)


class PubSubSystem:
    def __init__(self):
        self.topics = {}          
        self.lock = threading.Lock()  # ensures thread safety

    def subscribe(self, topic, subscriber):
        with self.lock:  # thread-safe subscription
            if topic not in self.topics:
                self.topics[topic] = []
            self.topics[topic].append(subscriber)

    def notify_subscribers(self, topic, message):
        with self.lock:  # thread-safe message delivery
            subscribers = self.topics.get(topic, []).copy()

        # Deliver messages in real-time
        for subscriber in subscribers:
            subscriber.receive(topic, message)


system = PubSubSystem()


sub1 = Subscriber("Alice")
sub2 = Subscriber("Bob")
sub3 = Subscriber("Charlie")


system.subscribe("Sports", sub1)
system.subscribe("Sports", sub2)
system.subscribe("News", sub3)


pub1 = Publisher("A", system)
pub2 = Publisher("B", system)

# Publish messages 
t1 = threading.Thread(target=pub1.publish, args=("Sports", "sports news...."))
t2 = threading.Thread(target=pub2.publish, args=("News", "Elections announced"))

t1.start()
t2.start()

t1.join()
t2.join()
