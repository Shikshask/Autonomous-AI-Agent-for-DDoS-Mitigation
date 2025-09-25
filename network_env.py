import gymnasium as gym
from gymnasium import spaces
import numpy as np

class NetworkEnv(gym.Env):
    # 1. Initialization (Defines the structure of S and A)
    def __init__(self, attack_threshold=0.5):
        super(NetworkEnv, self).__init__()
        self.attack_threshold = attack_threshold
        self.max_latency = 100  # Max acceptable latency (ms)
        self.current_latency = 10 # Start at low latency
        self.banned_ip_count = 0 
        
        # Define the Observation Space (State S)
        # 4 continuous features: [DDoS Score, Latency, CPU Load, Banned IPs]
        self.observation_space = spaces.Box(
            low=np.array([0.0, 0, 0, 0]), 
            high=np.array([1.0, self.max_latency, 100, 100]), 
            dtype=np.float32
        )
        
        # Define the Action Space (Discrete Actions A)
        # 4 discrete actions: 0=Do Nothing, 1=Ban IP, 2=Rate Limit, 3=Reroute
        self.action_space = spaces.Discrete(4) 
    
    # --- Helper Functions (Your Tools) ---
    def _apply_action(self, action):
        if action == 1: # Ban IP
            self.banned_ip_count += 1
            # Simulate slight reduction in attack load
            return 0.1
        elif action == 2: # Rate Limit
            # Simulate moderate reduction
            return 0.2
        elif action == 3: # Reroute Traffic
            # Simulate maximum reduction
            return 0.5
        return 0.0 # Do Nothing
    
    # 2. Reset Function (Starts a new simulation episode)
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.current_latency = 10
        self.banned_ip_count = 0
        # Simulate a random starting DDoS score (0.0 to 1.0)
        self.ddos_score = self.np_random.uniform(0.0, 1.0) 
        
        observation = np.array([self.ddos_score, self.current_latency, 50, self.banned_ip_count], dtype=np.float32)
        info = {}
        return observation, info

    # 3. Step Function (The core loop: takes action, returns new state/reward)
    def step(self, action):
        # Apply the chosen action and get its effect on the attack load
        mitigation_effect = self._apply_action(action)
        
        # --- Simulate Environment Dynamics ---
        # Attack effect: Latency increases based on DDoS score
        # The environment is "punishing" the latency based on attack score
        self.current_latency += self.ddos_score * 5
        
        # Mitigation effect: Latency decreases based on action effectiveness
        self.current_latency -= mitigation_effect * 10
        
        # Clamp latency to stay within bounds
        self.current_latency = np.clip(self.current_latency, 1, self.max_latency)

        # --- Calculate Reward (The most important part) ---
        reward = 0
        terminated = False
        
        if self.current_latency > 80:
            reward = -10 # Severe penalty for high latency
        elif self.current_latency < 20 and self.ddos_score > self.attack_threshold:
            reward = +5 # Reward for keeping service up during an attack
        elif action != 0 and self.ddos_score < self.attack_threshold:
            reward = -5 # Penalty (False Positive) for taking action when no attack is present
        else:
            reward = 1 # Small reward for surviving one timestep
            
        # End episode if attack is successfully neutralized (Latency is very low and attack was present)
        if self.current_latency < 5 and self.ddos_score > self.attack_threshold:
            reward += 50 # Bonus reward for successful mitigation!
            terminated = True 
        
        # Create the new observation (S')
        observation = np.array([self.ddos_score, self.current_latency, 50, self.banned_ip_count], dtype=np.float32)
        truncated = False
        info = {}
        
        return observation, reward, terminated, truncated, info