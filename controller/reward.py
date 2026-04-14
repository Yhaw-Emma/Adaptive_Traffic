class RewardCalculator:
    def __init__(self):
        pass

    def calculate_reward(self, current_state):
        # Current state is a tuple of (h_disc, o_disc) for each lane
        # Let's sum the h_disc (halting count discretization)
        # Higher h_disc = more halting = lower reward
        total_h_disc = sum(current_state[0::2])
        return -total_h_disc
