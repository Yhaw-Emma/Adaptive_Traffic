import traci

class StateExtractor:
    def __init__(self, junction_id):
        self.junction_id = junction_id
        self.lanes = list(dict.fromkeys(traci.trafficlight.getControlledLanes(junction_id)))

    def get_state(self):
        # State: List of discretized (halting_count, occupancy) for each unique lane
        state = []
        for lane_id in self.lanes:
            halting_count = traci.lane.getLastStepHaltingNumber(lane_id)
            occupancy = traci.lane.getLastStepOccupancy(lane_id) # 0 to 1

            # Discretize for Q-Table (otherwise state space is too large)
            # Halting count: 0, 1-5, 5+
            h_disc = 0 if halting_count == 0 else (1 if halting_count <= 5 else 2)
            # Occupancy: low (<0.3), med (0.3-0.7), high (>0.7)
            o_disc = 0 if occupancy < 0.3 else (1 if occupancy < 0.7 else 2)

            state.extend([h_disc, o_disc])

        return tuple(state)
