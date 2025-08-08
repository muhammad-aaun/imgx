from PIL import Image # type: ignore
import os
import questionary  # type: ignore
from questionary import Choice  # type: ignore
from rich import print  # type: ignore
from pyfiglet import figlet_format  # type: ignore
from rich.console import Console # type: ignore
from rich.text import Text # type: ignore

def main():
    console = Console()
    ascii_art = figlet_format("Image Changer", font="slant")

    # Define a gradient palette
    colors = ["red", "magenta", "purple4", "blue", "cyan"]

    lines = ascii_art.splitlines()
    for i, line in enumerate(lines):
        color = colors[i % len(colors)]
        console.print(line, style=color)

    image_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.tiff')

    base_path = "/home/m-aaun/"

    def list_visible_dirs_and_images(path):
        return [
            item for item in os.listdir(path)
            if not item.startswith('.') and (
                os.path.isdir(os.path.join(path, item)) or
                item.lower().endswith(image_extensions)
            )
        ]

    def browse_files(start_path):
        current_path = start_path

        while True:
            entries = list_visible_dirs_and_images(current_path)

            # Add ".." to go back if not at base_path
            if os.path.abspath(current_path) != os.path.abspath(base_path):
                entries.insert(0, "<< Back")

            selected = questionary.select(
                f"Current: {current_path}",
                choices=entries
            ).ask()

            if not selected:
                return None  # User cancelled

            selected_path = os.path.join(current_path, selected)

            if selected == "<< Back":
                current_path = os.path.dirname(current_path)
            elif os.path.isdir(selected_path):
                current_path = selected_path  # go into folder
            else:
                return selected_path  # selected an image

    img_path = browse_files(base_path)

    if img_path:
        print(f"\n[bold green]✅ Image selected: {img_path}")
    else:
        print("\n❌[red] No image selected.")

    # Format selection
    into = questionary.select(
        "Select the output format:",
        choices=[
            Choice("1) .png", value=".png"),
            Choice("2) .webp", value=".webp"),
            Choice("3) .jpg", value=".jpg"),
            Choice("4) .jpeg", value=".jpeg")
        ]
    ).ask()

    # Safe base path
    base, _ = os.path.splitext(img_path)
    result_path = base + into

    # Try saving
    try:
        with Image.open(img_path) as img:
            img.save(result_path)
            print(f"✅ Image saved as: {result_path}")
    except Exception as e:
        print("❌ Error converting image:", e)
