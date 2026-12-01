from PIL import Image
import os

def create_sticker(image_path, output_path):
    image = Image.open(image_path).convert("RGBA")

    # Resize gambar
    image.thumbnail((512, 512))

    # Simpan sebagai WebP
    image.save(
        output_path,
        "WEBP",
        quality=90
    )

    return output_path


import subprocess

def video_to_image(video_path, output_path):
    subprocess.run([
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-ss", "00:00:01",
        "-frames:v", "1",
        output_path
    ], check=True)

    return output_path