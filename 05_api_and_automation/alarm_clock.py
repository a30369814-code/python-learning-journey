import datetime
import time
from pathlib import Path
import pygame


def set_alarm(alarm_time: str, sound_file: Path) -> None:
    pygame.mixer.init()
    print(f"Alarm set for {alarm_time}")
    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        if current_time == alarm_time:
            print("Wake up!")
            pygame.mixer.music.load(str(sound_file))
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(0.25)
            break
        time.sleep(1)


if __name__ == "__main__":
    alarm = input("Alarm time (HH:MM:SS): ").strip()
    audio_path = Path(input("Path to your MP3/WAV file: ").strip()).expanduser()
    if not audio_path.is_file():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")
    set_alarm(alarm, audio_path)
