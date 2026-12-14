from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, vehicle_id, brand, model, daily_rate):
        self._vehicle_id = str(vehicle_id)
        self._brand = brand.strip()
        self._model = model.strip()
        self._daily_rate = float(daily_rate)

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @property
    def daily_rate(self):
        return self._daily_rate

    @abstractmethod
    def vehicle_type(self):
        pass

    @abstractmethod
    def display_details(self):
        pass


class Car(Vehicle):
    def __init__(self, vehicle_id, brand, model, daily_rate, seats=4):
        super().__init__(vehicle_id, brand, model, daily_rate)
        self.seats = int(seats)

    def vehicle_type(self):
        return "Car"

    def display_details(self):
        return f"{self._brand} {self._model} | Car | {self.seats} seats | Rs. {self.daily_rate}/day"


class Bike(Vehicle):
    def __init__(self, vehicle_id, brand, model, daily_rate, engine_cc=125):
        super().__init__(vehicle_id, brand, model, daily_rate)
        self.engine_cc = int(engine_cc)

    def vehicle_type(self):
        return "Bike"

    def display_details(self):
        return f"{self._brand} {self._model} | Bike | {self.engine_cc}cc | Rs. {self.daily_rate}/day"
