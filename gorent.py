from abc import ABC, abstractmethod


class RentalError(Exception):
    pass

class VehicleNotFoundError(RentalError):
    pass

class VehicleUnavailableError(RentalError):
    pass

class AccessDeniedError(RentalError):
    pass


class Client:
    def __init__(self, name, age, has_license=False, balance=0.0):
        if age < 14 or balance < 0:
            raise ValueError()
        self._name = name
        self._age = age
        self._has_license = has_license
        self._balance = float(balance)

    @property
    def name(self): return self._name
    @property
    def age(self): return self._age
    @property
    def has_license(self): return self._has_license
    @property
    def balance(self): return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError()
        self._balance += amount

    def charge(self, amount):
        if amount < 0:
            raise ValueError()
        self._balance -= amount

    def has_debt(self):
        return self._balance < 0


class Vehicle(ABC):
    kind = "vehicle"

    def __init__(self, vehicle_id, model, price_per_minute):
        self._vehicle_id = vehicle_id
        self._model = model
        self.price_per_minute = price_per_minute
        self._is_available = True
        self._mileage_km = 0

    @property
    def vehicle_id(self): return self._vehicle_id
    @property
    def model(self): return self._model
    @property
    def is_available(self): return self._is_available
    @property
    def mileage_km(self): return self._mileage_km

    @property
    def price_per_minute(self):
        return self._price_per_minute

    @price_per_minute.setter
    def price_per_minute(self, value):
        if value < 0:
            raise ValueError()
        self._price_per_minute = value

    def start_rent(self):
        if not self._is_available:
            raise VehicleUnavailableError()
        self._is_available = False

    def finish_rent(self, distance_km):
        if self._is_available:
            raise RentalError()
        if distance_km < 0:
            raise ValueError()
        self._mileage_km += distance_km
        self._is_available = True

    def can_be_rented_by(self, client):
        return self._is_available and not client.has_debt()

    @abstractmethod
    def calculate_cost(self, minutes, distance_km):
        pass

    def __str__(self):
        return f"{self.kind} {self.vehicle_id} ({self.model}) - {self.price_per_minute}"


class Bike(Vehicle):
    kind = "bike"
    MAX_COST = 500

    def calculate_cost(self, minutes, distance_km):
        return min(minutes * self.price_per_minute, self.MAX_COST)


class ElectricScooter(Vehicle):
    kind = "scooter"
    START_PRICE = 50
    MIN_BATTERY = 15
    DISCHARGE = 5

    def __init__(self, vehicle_id, model, price_per_minute, battery=100):
        super().__init__(vehicle_id, model, price_per_minute)
        if not (0 <= battery <= 100):
            raise ValueError()
        self._battery = battery

    @property
    def battery(self): return self._battery

    def charge(self):
        self._battery = 100

    def finish_rent(self, distance_km):
        super().finish_rent(distance_km)
        self._battery = max(0, self._battery - distance_km * self.DISCHARGE)

    def can_be_rented_by(self, client):
        return super().can_be_rented_by(client) and self._battery >= self.MIN_BATTERY

    def calculate_cost(self, minutes, distance_km):
        return self.START_PRICE + minutes * self.price_per_minute

    def __str__(self):
        return f"{super().__str__()}, заряд {self._battery}%"


class Car(Vehicle):
    kind = "car"
    KM_PRICE = 10
    INSURANCE = 200
    MIN_AGE = 21

    def can_be_rented_by(self, client):
        return super().can_be_rented_by(client) and client.has_license and client.age >= self.MIN_AGE

    def calculate_cost(self, minutes, distance_km):
        return minutes * self.price_per_minute + distance_km * self.KM_PRICE + self.INSURANCE


class Rental:
    def __init__(self, client, vehicle):
        self._client = client
        self._vehicle = vehicle
        self._cost = None
        self._is_finished = False

    @property
    def client(self): return self._client
    @property
    def vehicle(self): return self._vehicle
    @property
    def cost(self): return self._cost
    @property
    def is_finished(self): return self._is_finished

    def close(self, cost):
        self._cost = cost
        self._is_finished = True


class RentalService:
    def __init__(self):
        self._vehicles = {}
        self._rentals = []

    def add_vehicle(self, vehicle):
        if vehicle.vehicle_id in self._vehicles:
            raise ValueError()
        self._vehicles[vehicle.vehicle_id] = vehicle

    def get_vehicle(self, vehicle_id):
        if vehicle_id not in self._vehicles:
            raise VehicleNotFoundError()
        return self._vehicles[vehicle_id]

    def available_vehicles(self, client=None):
        if client is None:
            return [v for v in self._vehicles.values() if v.is_available]
        return [v for v in self._vehicles.values() if v.can_be_rented_by(client)]

    def start_rental(self, client, vehicle_id):
        vehicle = self.get_vehicle(vehicle_id)
        if not vehicle.is_available:
            raise VehicleUnavailableError()
        if not vehicle.can_be_rented_by(client):
            raise AccessDeniedError()
        vehicle.start_rent()
        rental = Rental(client, vehicle)
        self._rentals.append(rental)
        return rental

    def finish_rental(self, rental, minutes, distance_km):
        if rental.is_finished:
            raise RentalError()
        if minutes <= 0:
            raise ValueError()
        cost = round(rental.vehicle.calculate_cost(minutes, distance_km), 2)
        rental.vehicle.finish_rent(distance_km)
        rental.client.charge(cost)
        rental.close(cost)
        return cost

    def total_revenue(self):
        return sum(r.cost for r in self._rentals if r.is_finished)

    def revenue_by_kind(self):
        stats = {}
        for r in self._rentals:
            if r.is_finished:
                stats[r.vehicle.kind] = stats.get(r.vehicle.kind, 0) + r.cost
        return stats


if __name__ == "__main__":
    service = RentalService()
    service.add_vehicle(Car("C-1", "Kia Rio", 12))
    service.add_vehicle(ElectricScooter("S-1", "Ninebot", 7))

    anna = Client("Анна", 25, has_license=True, balance=2000)
    petya = Client("Петя", 19, balance=100)

    try:
        service.start_rental(petya, "C-1")
    except AccessDeniedError as e:
        print("Отказ:", e)

    ride = service.start_rental(petya, "S-1")
    print("Самокат:", service.finish_rental(ride, 20, 4), "Р, баланс Пети:", petya.balance)

