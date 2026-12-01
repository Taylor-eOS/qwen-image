import sys
import itertools
from pathlib import Path
import batch
import utils
from settings import EDIT_PIXEL_FACTOR
try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow is missing. Run: sudo apt install python3-pil")

IMAGE_DIR = Path(__file__).resolve().parent
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}

def target_size(image_path):
    with Image.open(image_path) as image:
        width, height = image.size
    utils.check_size(width, height, EDIT_PIXEL_FACTOR)
    return width, height

def natural_key(name):
    key = []
    for is_number, group in itertools.groupby(name, str.isdecimal):
        text = "".join(group)
        if is_number:
            key.append((0, int(text), ""))
        else:
            key.append((1, 0, text.casefold().replace(".", "\x01")))
    return key + [(2, 0, name)]

def find_images():
    found = [path for path in IMAGE_DIR.iterdir() if path.is_file() and not path.name.startswith(".") and path.suffix.lower() in IMAGE_EXTENSIONS and "_seed" not in path.stem]
    return sorted(found, key=lambda path: natural_key(path.name))

def choose_image():
    images = find_images()
    if images:
        for number, path in enumerate(images, 1):
            print(f"{number}. {path.name}")
        answer = input("Image number or path (1): ")
    else:
        answer = input("No images found in folder. Path to the image: ")
    answer = answer.strip().strip("'\"")
    if images and not answer:
        return images[0]
    if answer.isdigit():
        index = int(answer)
        if not 1 <= index <= len(images):
            sys.exit(f"Invalid number: {index}")
        return images[index - 1]
    path = Path(answer).expanduser()
    if not path.is_file():
        sys.exit(f"Image not found: {path}")
    return path

def pair_with_folder(prompts):
    images = find_images()
    if not images:
        sys.exit(f"No images found in {IMAGE_DIR}")
    if len(prompts) == 1:
        return [(prompts[0], image) for image in images]
    if len(images) != len(prompts):
        sys.exit(f"Found {len(prompts)} prompts but {len(images)} images in {IMAGE_DIR}, the counts must match")
    return list(zip(prompts, images))

def build_items(prompts):
    if batch.FROM_FILE:
        return pair_with_folder(prompts)
    return [(prompts[0], choose_image())]

def run_edit(item):
    prompt, image_path = item
    width, height = target_size(image_path)
    print(f"Image: {image_path.name}")
    seed = utils.choose_seed()
    output = utils.make_output(image_path.stem, seed)
    extra = [
        "-r", str(image_path),
        "-W", str(width),
        "-H", str(height),
        "--seed", str(seed),
        "-o", str(output),
    ]
    return utils.run_sd(utils.build_command(extra, prompt), output)

def main():
    prompts = batch.choose_prompts("Edit prompt")
    items = build_items(prompts)
    for _, image_path in items:
        target_size(image_path)
    utils.ensure_sd_cli()
    utils.fetch_models(vision=True)
    batch.run_all(items, run_edit)

if __name__ == "__main__":
    main()
