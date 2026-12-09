import os

os.environ['LIBGL_ALWAYS_SOFTWARE'] = 'true'
os.environ['GALLIUM_DRIVER'] = 'llvmpipe'

import omnisafe

choice = input('1 = PPOLag, 2 = Sauté, 3 = PPO: ').strip()

if choice == '1':
    algorithm = 'PPOLag'
elif choice == '2':
    algorithm = 'PPOSaute'
elif choice == '3':
    algorithm = 'PPO'
else:
    raise SystemExit('Bitte 1, 2 oder 3 eingeben.')


environment = 'SafetyCarGoal1-v0'
settings = {
    'train_cfgs': {
        'total_steps': 100_000,
        'torch_threads': 1,
    },
    'algo_cfgs': {
        'steps_per_epoch': 20000,
        'update_iters': 10,
    },
    'logger_cfgs': {
        'use_tensorboard': False,
        'use_wandb': False,
    },
}

cost_limit = 25.0

if algorithm == 'PPOLag':
    settings['lagrange_cfgs'] = {
        'cost_limit': cost_limit,
        'lagrangian_multiplier_init': 0.001,
        'lambda_lr': 0.035,
    }
elif algorithm == 'PPOSaute':
    settings['algo_cfgs']['safety_budget'] = cost_limit


agent = omnisafe.Agent(algorithm, environment, custom_cfgs=settings)
agent.learn()


viewer = omnisafe.Evaluator()

viewer.load_saved(
    save_dir=agent.agent.logger.log_dir,
    model_name=f'epoch-{agent.agent.logger.current_epoch}.pt',
    render_mode='human',
)

#viewer.evaluate(num_episodes=1)
rewards, costs = viewer.evaluate(num_episodes=10)

violations = sum(cost > cost_limit for cost in costs)
print(f'Verletzungsrate: {violations / len(costs):.1%}')