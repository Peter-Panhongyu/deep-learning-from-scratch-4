import numpy as np
import gymnasium as gym
import time

env = gym.make('CartPole-v1',render_mode='human')
print(env.action_space)
print(env.observation_space)
state ,info= env.reset()
print(state)
done = False

while not done:
    env.render()
    time.sleep(0.05)
    action = np.random.choice([0, 1])
    cart_pos, cart_vel, pole_angle, pole_vel = state
    if pole_vel>0.1:
        action = 1
    elif pole_vel<-0.1:
        action = 0
    elif pole_angle<0:
        action = 0
    elif pole_angle>0:
        action = 1
    # if np.random.rand() < 0.2:
    #     if cart_pos<0:
    #         action = 1
    #     elif cart_pos>0:
    #         action = 0

    next_state, reward, done, truncated,info = env.step(action)
    state = next_state
    print(action,next_state, reward, done, truncated)
env.close()