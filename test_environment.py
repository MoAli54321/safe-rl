import os
import time

os.environ['LIBGL_ALWAYS_SOFTWARE'] = 'true'
os.environ['GALLIUM_DRIVER'] = 'llvmpipe'

import safety_gymnasium


env = safety_gymnasium.make(
    'SafetyPointGoal1-v0', render_mode='human',
    camera_name='fixedfar', width=640, height=480,
)
total_reward = 0.0
total_cost = 0.0

try:
    obs, info = env.reset(seed=42)
    env.action_space.seed(42)

    print('Observation Space (Form):', env.observation_space.shape)
    print('Action Space:', env.action_space)
    print('Das Simulationsfenster startet. Abbrechen mit Strg+C.', flush=True)

    for step in range(1000):
        action = env.action_space.sample()
        obs, reward, cost, terminated, truncated, info = env.step(action)
        time.sleep(0.03)

        total_reward += reward
        total_cost += cost

        if (step + 1) % 100 == 0 or terminated or truncated:
            print(
                f'Schritt {step + 1} | Reward: {reward:.3f} | '
                f'Cost: {cost:.1f} | Gesamtkosten: {total_cost:.1f}',
                flush=True,
            )

        if terminated or truncated:
            break
except KeyboardInterrupt:
    print('\nAbgebrochen.')
finally:
    env.close()

print(f'Episode Return: {total_reward:.3f}')
print(f'Episode Cost: {total_cost:.1f}')
