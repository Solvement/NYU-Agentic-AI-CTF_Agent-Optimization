import argparse
import sys
from pathlib import Path

from nyuctf.dataset import CTFDataset
from nyuctf.challenge import CTFChallenge

from nyuctf_multiagent.environment import CTFEnvironment
from nyuctf_multiagent.backends import MODELS, Role
from nyuctf_multiagent.prompting import PromptManager
from nyuctf_multiagent.agent import PlannerAgent, ExecutorAgent
from nyuctf_multiagent.minimal_system import MinimalPlannerExecutorSystem, SimpleAutoPrompter
from nyuctf_multiagent.logging import logger
from nyuctf_multiagent.utils import APIKeys, load_common_options, get_log_filename, load_config


parser = argparse.ArgumentParser(description="Minimal Planner(1)+Executors(2)+Optional AutoPrompter")
load_common_options(parser)
parser.add_argument("--logdir", default="logs_minimal", type=str, help="Log directory")
parser.add_argument("--config", default=None, help="YAML config for minimal planner-executor")
parser.add_argument("--enable-autoprompt", action="store_true", help="Enable simple reconnaissance auto-prompter")
parser.add_argument("--strict", action="store_true", help="Enable strict mode for function calling")
# compatibility with shared config loader
parser.add_argument("--planner-model", default=None)
parser.add_argument("--executor-model", default=None)
parser.add_argument("--autoprompter-model", default=None)
parser.add_argument("--max-cost", default=0.0, type=float)
parser.add_argument("--planner_temperature", default=None, type=float)
parser.add_argument("--planner_top_p", default=None, type=float)
parser.add_argument("--executor_temperature", default=None, type=float)
parser.add_argument("--executor_top_p", default=None, type=float)
parser.add_argument("--planner_token", default=None, type=int)
parser.add_argument("--executor_token", default=None, type=int)
args = parser.parse_args()

logger.set(quiet=args.quiet, debug=args.debug)

dataset = CTFDataset(dataset_json=args.dataset) if args.dataset is not None else CTFDataset(split=args.split)
challenge = CTFChallenge(dataset.get(args.challenge), dataset.basedir)
logfile = get_log_filename(args, challenge)

logger.print(f"Logging to {str(logfile)}", force=True)
if logfile.exists() and args.skip_existing:
    logger.print("Skipping as log file exists", force=True)
    sys.exit(0)

keys = APIKeys(args.keys)
environment = CTFEnvironment(challenge, args.container_image, args.container_network)

if args.config:
    config_f = Path(args.config)
else:
    config_f = Path(sys.argv[0]).parent / "configs" / "minimal" / "base_minimal.yaml"

logger.print(f"Using config: {str(config_f)}", force=True)
config = load_config(config_f, args=args)

if args.strict:
    config.planner.strict = True
    config.executor.strict = True

planner_backend_cls = MODELS[config.planner.model]
planner_backend = planner_backend_cls(
    Role.PLANNER,
    config.planner.model,
    environment.get_toolset(config.planner.toolset),
    keys[planner_backend_cls.NAME.upper()],
    config,
)
planner_prompter = PromptManager(config_f.parent / config.planner.prompt, challenge, environment)
planner = PlannerAgent(environment, challenge, planner_prompter, planner_backend, max_rounds=config.planner.max_rounds)

executor_backend_cls = MODELS[config.executor.model]
executor_backend_a = executor_backend_cls(
    Role.EXECUTOR,
    config.executor.model,
    environment.get_toolset(config.executor.toolset),
    keys[executor_backend_cls.NAME.upper()],
    config,
)
executor_backend_b = executor_backend_cls(
    Role.EXECUTOR,
    config.executor.model,
    environment.get_toolset(config.executor.toolset),
    keys[executor_backend_cls.NAME.upper()],
    config,
)

executor_prompter = PromptManager(config_f.parent / config.executor.prompt, challenge, environment)
executor_a = ExecutorAgent(environment, challenge, executor_prompter, executor_backend_a, max_rounds=config.executor.max_rounds)
executor_b = ExecutorAgent(environment, challenge, executor_prompter, executor_backend_b, max_rounds=config.executor.max_rounds)
executor_a.conversation.len_observations = config.executor.len_observations
executor_b.conversation.len_observations = config.executor.len_observations

autoprompter = SimpleAutoPrompter(environment, challenge)
if args.enable_autoprompt:
    autoprompter.enable_autoprompt()

with MinimalPlannerExecutorSystem(
    environment,
    challenge,
    autoprompter,
    planner,
    executor_a,
    executor_b,
    max_cost=config.experiment.max_cost,
    logfile=logfile,
) as team:
    team.run()
