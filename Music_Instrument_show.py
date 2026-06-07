from abc import ABC, abstractmethod

class MusicInstrument(ABC):

    def __init__(self, name,sound):
        self.name = name
        self.sound = sound

#concrete method
    def display(self):
        print(f"{self.name} produces sound like {self.sound}")

#concrete method
    @abstractmethod
    def play(self):
        pass

#Child class 1
class Guitar(MusicInstrument):

    def __init__(self, name, sound, strings):
        super().__init__(name, sound)
        self.strings = strings
        print(f"{self.name} has {self.strings} strings.")

    def play(self):
        print(f"{self.name} is played by strumming its {self.strings} strings.")

#Child class 2
class Piano(MusicInstrument):

    def __init__(self, name, sound, keys):
        super().__init__(name, sound)
        self.keys = keys
        print(f"{self.name} has {self.keys} keys.")

    def play(self):
        print(f"{self.name} is played by pressing its {self.keys} keys.")

# Child class 3
class Violin(MusicInstrument):

    def __init__(self, name, sound, strings):
        super().__init__(name, sound)
        self.strings = strings
        print(f"{self.name} has {self.strings} strings.")

    def play(self):
        print(f"{self.name} is played with a bow across its {self.strings} strings.")

# Creating objects of the child classes

if __name__ == "__main__":
    guitar = Guitar("Guitar", "Strum", 6)
    piano = Piano("Piano", "Melody", 88)
    violin = Violin("Violin", "Screech", 4)

    print("=== Music Instrument Show ===")

    for instrument in (guitar, piano, violin):
        instrument.display()
        instrument.play()
        print()