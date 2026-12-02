import pandas as pd
from final_project.place import Place
from final_project.host import Host


class City:
    """
    Airbnb market simulation on a square grid of places.

    The city has size x size places. At the start each place belongs to a
    different host (one place per host). Every step (one month), places get
    guests, hosts collect rental profits, and hosts can bid to buy
    neighbouring places. The city acts as the market: it collects the bids,
    decides which ones are approved and executes the sales.

    Attributes:
        size (int): Number of places per side of the grid (size x size places).
        area_rates (list of tuple): (low, high) nightly rate range for each of
            the 4 areas of the city. Each place draws its rate from the range
            of its area.
        step (int): Current simulation step (month). Starts at 0.
        version (str): Bidding rule used by hosts. "v0" = bid all available
            profits; any other value (e.g. "v1") = ask price + 10% of the spread.
        places (list of Place): All places, indexed by place_id.
            Created in initialize().
        hosts (list of Host): All hosts, indexed by host_id.
            Created in initialize().
    """

    def __init__(self, size, area_rates, version="v0"):
        """
        Store the basic parameters of the city.

        Places and hosts are not created here; call initialize() before
        running the simulation.

        Args:
            size (int): Number of places per side of the grid.
            area_rates (list of tuple): (low, high) rate range for each area.
            version (str, optional): Bidding rule, "v0" (default) or "v1".
        """
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.version = version

    def initialize(self):
        """
        Create all places and hosts of the city.

        One place is created for every cell of the grid, and setup() assigns
        its neighbours, area, rate and initial price. Then one host is created
        per place, so at step 0 every host owns exactly one place
        (host_id == place_id).
        """
        # Create the size x size places; at the start, place i belongs to host i
        self.places = []
        for pid in range(self.size * self.size):
            place = Place(place_id=pid, host_id=pid, city=self)
            place.setup()
            self.places.append(place)

        # Create one host per place, owning that place
        self.hosts = []
        for place in self.places:
            host = Host(host_id=place.host_id, place=place, city=self)
            self.hosts.append(host)

    def approve_bids(self, bids):
        """
        Decide which bids are accepted in the current step.

        Bids are sorted by spread (buyer's profits minus the ask price), from
        highest to lowest, so the buyers with more money left over have
        priority. Going down the list, a bid is approved only if:
          - the buyer has not already bought a place in this step, and
          - the place has not already been sold in this step.
        So each buyer buys at most one place and each place is sold at most
        once per step.

        Args:
            bids (list of dict): Bids made by the hosts. Each bid has the keys
                'place_id', 'seller_id', 'buyer_id', 'spread' and 'bid_price'.

        Returns:
            list of dict: The approved bids (same format as the input).
            Empty list if there were no bids.
        """
        if not bids:
            return []

        # Highest spread first: these bids are approved first
        df_bids = pd.DataFrame(bids).sort_values(by='spread', ascending=False)

        approved = []
        buyers_done = set()   # buyers that already bought a place this step
        places_sold = set()   # places that were already sold this step

        for _, row in df_bids.iterrows():
            buyer_id = int(row['buyer_id'])
            place_id = int(row['place_id'])

            # Approve the bid only if neither the buyer nor the place is used yet
            if buyer_id not in buyers_done and place_id not in places_sold:
                approved.append(row.to_dict())
                buyers_done.add(buyer_id)
                places_sold.add(place_id)

        return approved

    def execute_transactions(self, transactions):
        """
        Carry out the approved sales.

        For every transaction, the buyer pays bid_price to the seller, the
        place moves from the seller's assets to the buyer's assets, and the
        sale price is saved in the place's price history for the current
        step (this becomes the new ask price of the place).

        Args:
            transactions (list of dict): Approved bids returned by
                approve_bids().
        """
        for tx in transactions:
            buyer = self.hosts[int(tx['buyer_id'])]
            seller = self.hosts[int(tx['seller_id'])]
            place = self.places[int(tx['place_id'])]
            bid_price = tx['bid_price']

            # Money goes from the buyer to the seller
            buyer.profits -= bid_price
            seller.profits += bid_price

            # The place changes owner
            buyer.assets.add(place.place_id)
            seller.assets.remove(place.place_id)
            place.host_id = buyer.host_id

            # Record the sale price for this step (used as the next ask price)
            place.price[self.step] = bid_price

    def clear_market(self):
        """
        Run the market for the current step.

        Collects the bids of all hosts, approves the valid ones with
        approve_bids() and executes them with execute_transactions().

        Returns:
            list of dict: The transactions made in this step
            (empty if there were none).
        """
        # Gather the bids of every host
        all_bids = []
        for host in self.hosts:
            all_bids.extend(host.make_bids())

        approved = self.approve_bids(all_bids)
        if approved:
            self.execute_transactions(approved)
        return approved

    def iterate(self):
        """
        Advance the simulation by one step (one month).

        Order of the step:
          1. Increase the step counter.
          2. Update the occupancy of every place.
          3. Add the rental profits to every host.
          4. Clear the market (bids, approvals and sales).

        Returns:
            list of dict: The transactions made in this step.
        """
        self.step += 1
        for place in self.places:
            place.update_occupancy()
        for host in self.hosts:
            host.update_profits()
        return self.clear_market()
