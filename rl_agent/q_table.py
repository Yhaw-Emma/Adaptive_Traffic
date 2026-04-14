import json
import os

class QTable:
    def __init__(self, actions):
        self.actions = actions
        self.q_table = {}

    def get_q_value(self, state, action):
        return self.q_table.get(str(state), {}).get(str(action), 0.0)

    def update_q_value(self, state, action, value):
        state_str = str(state)
        action_str = str(action)
        if state_str not in self.q_table:
            self.q_table[state_str] = {str(a): 0.0 for a in self.actions}
        self.q_table[state_str][action_str] = value

    def get_best_action(self, state):
        state_str = str(state)
        if state_str not in self.q_table:
            return self.actions[0]

        state_actions = self.q_table[state_str]
        # Actions in the dict are strings due to JSON, convert back to original type
        best_action_str = max(state_actions, key=state_actions.get)

        # Match with original actions list to keep type consistency
        for action in self.actions:
            if str(action) == best_action_str:
                return action
        return best_action_str

    def save(self, filepath):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            json.dump(self.q_table, f)

    def load(self, filepath):
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                self.q_table = json.load(f)
