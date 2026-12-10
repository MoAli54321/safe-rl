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


results = []

for seed in [0, 1, 2]:
    print(f'\nTraining mit Seed {seed}')
    settings['seed'] = seed
    agent = omnisafe.Agent(algorithm, environment, custom_cfgs=settings)
    agent.learn()

    viewer = omnisafe.Evaluator()
    viewer.load_saved(
        save_dir=agent.agent.logger.log_dir,
        model_name=f'epoch-{agent.agent.logger.current_epoch}.pt',
        render_mode='human',
    )
    rewards, costs = viewer.evaluate(num_episodes=10)

    violations = sum(cost > cost_limit for cost in costs)
    results.append((seed, sum(rewards) / len(rewards), sum(costs) / len(costs), violations / len(costs)))
    print(f'Seed {seed} - Verletzungsrate: {results[-1][3]:.1%}')
    print(f'Trainingsdaten gespeichert unter: {agent.agent.logger.log_dir}')

print('\nErgebnisse aller Seeds:')
for seed, mean_reward, mean_cost, violation_rate in results:
    print(f'Seed {seed}: Reward {mean_reward:.2f}, Kosten {mean_cost:.2f}, Verletzungsrate {violation_rate:.1%}')
