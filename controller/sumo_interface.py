import os
import sys
import traci
from sumolib import checkBinary

class SumoInterface:
    def __init__(self, config_file, use_gui=False):
        self.config_file = config_file
        self.sumo_binary = checkBinary('sumo-gui' if use_gui else 'sumo')

    def start(self):
        traci.start([self.sumo_binary, "-c", self.config_file])

    def step(self):
        traci.simulationStep()

    def close(self):
        traci.close()

    def get_step_count(self):
        return traci.simulation.getTime()
