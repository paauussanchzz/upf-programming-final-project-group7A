import random
import numpy as np


class Place:
    """Represent an Airbnb property within the simulated city."""

    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        """Initialize neighbours, area, nightly rate and sale price."""

        # Convert the property ID into grid coordinates.
        n = self.city.size
        row = self.place_id // n
        col = self.place_id % n

        # Identify adjacent properties, including diagonal neighbours.
        # Exclude the property itself and positions outside the city.
        self.neighbours = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < n and 0 <= c < n:
                    self.neighbours.append(r * n + c)

        # Divide the city grid into four geographical areas.
        half = n // 2
        if row < half and col < half:
            self.area = 0
        elif row < half and col >= half:
            self.area = 1
        elif row >= half and col < half:
            self.area = 2
        else:
            self.area = 3

        # Generate a nightly rate within the area's price range.
        low, high = self.city.area_rates[self.area]
        self.rate = random.uniform(low, high)

        # Store the initial property value at month zero.
        self.price = {0: 900 * self.rate}

    def update_occupancy(self):
        """Update monthly occupancy according to the relative nightly rate."""

        # Calculate the average nightly rate in the same area.
        area_rates = [p.rate for p in self.city.places if p.area == self.area]
        mean_rate = np.mean(area_rates)

        # More expensive properties have a lower occupancy range.
        # Properties priced at or below the average have higher demand.
        if self.rate > mean_rate:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)
