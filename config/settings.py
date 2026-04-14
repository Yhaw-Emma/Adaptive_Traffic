import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUMO_CONFIG = os.path.join(BASE_DIR, "sumo_network", "config.sumocfg")
MODEL_SAVE_PATH = os.path.join(BASE_DIR, "results", "models", "rl_model.json")

# RL Hyperparameters
LEARNING_RATE = 0.1
DISCOUNT_FACTOR = 0.9
EPSILON = 0.1
EPISODES = 10
MAX_STEPS = 1000

# Traffic Light Settings
TL_ACTIONS = [0, 1]
