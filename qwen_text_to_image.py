import batch
import utils
from settings import DEFAULT_RESOLUTION, GEN_BASE_INSTRUCT

default_res = DEFAULT_RESOLUTION
width_input = input(f"Image width ({default_res}): ").strip()
WIDTH = int(width_input) if width_input else default_res
height_input = input(f"Image height ({WIDTH}): ").strip()
HEIGHT = int(height_input) if height_input else WIDTH

def run_generation(prompt):
    print(f"Prompt: {prompt[:80]}")
    seed = utils.choose_seed()
    output = utils.make_output("qwen", seed)
    extra = [
        "-W", str(WIDTH),
        "-H", str(HEIGHT),
        "--seed", str(seed),
        "-o", str(output),
    ]
    full_prompt = f"{GEN_BASE_INSTRUCT} {prompt}".strip()
    return utils.run_sd(utils.build_command(extra, full_prompt), output, True)

def main():
    utils.check_size(WIDTH, HEIGHT)
    prompts, _ = batch.choose_prompts("Prompt")
    utils.ensure_sd_cli()
    utils.fetch_models(vision=False)
    batch.run_all(prompts, run_generation)

if __name__ == "__main__":
    main()
