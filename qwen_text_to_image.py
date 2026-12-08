import batch
import utils
from settings import DEFAULT_W, DEFAULT_H, GEN_BASE_INSTRUCT

w = input(f"Image width ({DEFAULT_W}): ").strip()
WIDTH = int(w) if w else DEFAULT_W
h = input(f"Image height ({DEFAULT_H}): ").strip()
HEIGHT = int(h) if h else DEFAULT_H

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
    full_prompt = f"{prompt} {GEN_BASE_INSTRUCT}".strip()
    return utils.run_sd(utils.build_command(extra, full_prompt), output, True)

def main():
    utils.check_size(WIDTH, HEIGHT)
    prompts, _ = batch.choose_prompts("Prompt")
    utils.ensure_sd_cli()
    utils.fetch_models(vision=False)
    batch.run_all(prompts, run_generation)

if __name__ == "__main__":
    main()
