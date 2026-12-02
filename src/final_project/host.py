class Host:
    """Represent a host who owns properties and participates in the market."""

    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area
        self.assets = {place.place_id}

    def update_profits(self):
        """Accumulate monthly rental income from all owned properties."""

        # Rental income depends on the nightly rate and occupancy.
        for pid in self.assets:
            place = self.city.places[pid]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """Generate affordable bids for neighbouring properties."""

        # Identify potential purchases without duplicating properties.
        opportunities = set()

        for pid in self.assets:
            place = self.city.places[pid]
            for neighbour_id in place.neighbours:
                if neighbour_id not in self.assets:
                    opportunities.add(neighbour_id)

        bids = []

        for pid in opportunities:
            place = self.city.places[pid]

            # Use the most recent sale price as the asking price.
            latest_step = max(place.price.keys())
            ask_price = place.price[latest_step]

            # Only consider properties the host can afford.
            if self.profits >= ask_price:
                spread = self.profits - ask_price

                # Original rule (v0): bid all available profits
                # bid_price = self.profits

                if self.city.version == "v0":
                    bid_price = self.profits
                else:
                    # Modified rule (v1): ask price + 10% of spread
                    # This allows buyers to retain part of their funds.
                    bid_price = ask_price + 0.1 * spread

                # Store the information required to process the bid.
                bid = {
                    'place_id': pid,
                    'seller_id': place.host_id,
                    'buyer_id': self.host_id,
                    'spread': spread,
                    'bid_price': bid_price,
                }

                bids.append(bid)

        return bids
