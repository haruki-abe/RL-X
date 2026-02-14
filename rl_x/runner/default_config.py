from ml_collections import config_dict
import time
import random
import string

def get_config(runner_mode):
    config = config_dict.ConfigDict()

    config.mode = runner_mode

    config.track_console = False
    config.track_tb = False
    config.track_wandb = False
    config.wandb_entity = "placeholder"
    config.project_name = "placeholder"
    config.exp_name = "placeholder"
    random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=5))
    config.run_name = f"{int(time.time())}_{random_suffix}"
    config.notes = "placeholder"

    config.save_model = False
    config.load_model = ""

    config.nr_test_episodes = 10  # if runner mode = test
    config.nr_collect_episodes = 1000  # if runner mode = collect
    config.collect_save_path = "collected_data"  # if runner mode = collect
    config.collect_robot = "all" # if runner mode = collect, "all" or ""unitree_a1" etc.

    return config
