from abc import ABC, abstractmethod

class Sensor(ABC):

    @abstractmethod
    def get_reading(self):
        pass

class PHSensor(Sensor):

    def get_reading(self):
        print("[pH Sensor] Reading: 7.2 pH (Neutral)")

class TempSensor(Sensor):

    def get_reading(self):
        print("[Temperature Sensor] Reading: 24.5°C")

print("--- Lab Inventory System ---")

my_ph = PHSensor()
my_temp = TempSensor()

my_ph.get_reading()
my_temp.get_reading()

print("----------------------------")

