import random
from rl_agent.q_table import QTable

class Agent:
    def __init__(self, actions, learning_rate=0.1, discount_factor=0.9, epsilon=0.1):
        self.actions = actions
        self.lr = learning_rate
        self.gamma = discount_factor
        self.epsilon = epsilon
        self.q_table = QTable(actions)

    def choose_action(self, state, explore=True):
        if explore and random.random() < self.epsilon:
            return random.choice(self.actions)
        return self.q_table.get_best_action(state)

    def learn(self, state, action, reward, next_state):
        current_q = self.q_table.get_q_value(state, action)

        # Q-learning update rule
        next_best_action = self.q_table.get_best_action(next_state)
        next_max_q = self.q_table.get_q_value(next_state, next_best_action)

        new_q = current_q + self.lr * (reward + self.gamma * next_max_q - current_q)
        self.q_table.update_q_value(state, action, new_q)

    def save_model(self, filepath):
        self.q_table.save(filepath)

    def load_model(self, filepath):
        self.q_table.load(filepath)
