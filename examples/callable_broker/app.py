import dramatiq
from dramatiq.brokers.rabbitmq import RabbitmqBroker


import utils.transport
import utils.session
def setup_broker():
    print("Setting up broker...")
    broker = RabbitmqBroker()
    dramatiq.set_broker(broker)
