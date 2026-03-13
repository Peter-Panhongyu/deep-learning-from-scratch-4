import copy
from collections import deque
import random
import matplotlib.pyplot as plt
import numpy as np
from dezero import Model
from dezero import optimizers
import dezero.functions as F
import dezero.layers as L
import gymnasium as gym
from ch08.dqn import load_npz
from dqn import DQNAgent

env = gym.make('CartPole-v0',render_mode='human')
agent = DQNAgent()
load_npz(agent.qnet, 'qnet200.npz')
agent.epsilon = 0
state,info = env.reset()
done = False
total_reward = 0

while not done:
    action = agent.get_action(state)
    next_state, reward, done,truncated, info = env.step(action)
    state = next_state
    total_reward += reward
    env.render()
print('Total Reward:', total_reward)