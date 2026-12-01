import subprocess

def extract_audio(video_path, output_path):
    subprocess.run([
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-vn",
        "-ac", "1",
        "-c:a", "libopus",
        "-b:a", "64k",
        output_path
    ], check=True)

    return output_path