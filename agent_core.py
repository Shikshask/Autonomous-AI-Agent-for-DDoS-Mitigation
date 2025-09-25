from network_env import NetworkEnv
from stable_baselines3 import DQN
from stable_baselines3.common.env_checker import check_env

# --- 1. Verify the Environment ---
# It's always a good idea to check your custom Gym environment first.
env = NetworkEnv()
check_env(env)
print("Environment check passed! Ready for training.")

# --- 2. Create the Agent ---
# DQN (Deep Q-Network) is a good starting point for discrete action spaces.
# 'MlpPolicy' means it uses a simple Multi-Layer Perceptron (Neural Network).
model = DQN("MlpPolicy", 
            env, 
            learning_rate=1e-3, 
            buffer_size=10000, 
            learning_starts=1000, 
            batch_size=32, 
            gamma=0.99, 
            verbose=1, # Prints training progress
            tensorboard_log="./ddos_agent_tensorboard/")

# --- 3. Train the Agent ---
# Train the agent for 100,000 steps. This will take some time, but RL needs many steps!
print("\n--- Starting Agent Training (100,000 steps) ---")
model.learn(total_timesteps=100000)

# --- 4. Save the Trained Model ---
model.save("ddos_mitigation_agent")
print("\n--- Agent training complete and model saved as ddos_mitigation_agent.zip ---")

# --- 5. Test the Trained Agent (Evaluation) ---
print("\n--- Starting Evaluation (10 Test Episodes) ---")
episodes = 10
total_reward = 0

# Load the saved model (optional, but good practice)
loaded_model = DQN.load("ddos_mitigation_agent")

for episode in range(episodes):
    obs, info = env.reset()
    done = False
    episode_reward = 0
    
    while not done:
        # The agent chooses the action based on the observation
        action, _ = loaded_model.predict(obs, deterministic=True) 
        
        # The environment executes the action
        obs, reward, terminated, truncated, info = env.step(action)
        done = terminated or truncated
        episode_reward += reward
        
    total_reward += episode_reward
    print(f"Episode {episode + 1}: Reward = {episode_reward:.2f}, Final Latency = {obs[1]:.2f}")

avg_reward = total_reward / episodes
print(f"\nAverage Reward over {episodes} episodes: {avg_reward:.2f}")