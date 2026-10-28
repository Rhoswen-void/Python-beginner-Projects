#Python Program that works with alarm clocks
import time
import datetime
import pygame

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file = "Audio_files\\Obstacle - Televisions.mp3"
    is_running = True

    while is_running:
        current = datetime.datetime.now().strftime("%H:%M:%S")
        print(current)

        if current == alarm_time:
            print("WAKE UP!!!")

            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                time.sleep(1)

            is_running = False

        time.sleep(1)

        

    

if __name__ == "__main__":
    alarm_time = input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)
