from __future__ import annotations
from functools import total_ordering

from typing import override


@total_ordering
class Note:

    __notes = {"C": 1, "D": 2, "E": 3, "F": 4, "G": 5, "A": 6, "B": 7}

    def __init__(self, note: str, octave: int) -> None:
        self.note = note.upper()
        self.octave = octave
        self.__note_value = Note.__calculate_note_value(self.note, self.octave)


    @staticmethod
    def __calculate_note_value(note: str, octave: int) -> int:
        if note not in Note.__notes:
            raise ValueError(f"Invalid note string: {note}")
        if octave < 0 or octave > 10:
            raise ValueError(f"Invalid octave number: {octave}")
        return Note.__notes[note] + ((octave + 1) * 7)

    @override
    def __eq__(self, other):
        return self.__note_value == other.__note_value

    def __lt__(self, other: Note) -> bool:
        return self.__note_value < other.__note_value

    @override
    def __str__(self):
        return f"{self.note}{self.octave}"

    @staticmethod
    def from_string(note_as_str: str) -> Note:
        if len(note_as_str) != 2:
            raise ValueError(f"Invalid note string: {note_as_str}")
        note = note_as_str[0]
        octave = int(note_as_str[1])
        return Note(note, octave)


Song = list[Note]


class Singer:

    def __init__(self, lowest_note: Note, highest_note: Note) -> None:
        if lowest_note >= highest_note:
            raise ValueError(f"Invalid lowest note number: {lowest_note}")
        self.lowest_note = lowest_note
        self.highest_note = highest_note

    def can_sing_note(self, note: Note) -> bool:
        return self.lowest_note <= note <= self.highest_note

    def can_sing_song(self, song: Song) -> bool:
        for note in song:
            if not self.can_sing_note(note):
                print(f"Cannot sing {note}")
                return False
        return True

    @staticmethod
    def from_string(lowest_note_as_str: str, highest_notes_as_str: str) -> Singer:
        return Singer(Note.from_string(lowest_note_as_str), Note.from_string(highest_notes_as_str))



lowest_note = "B3"
highest_note = "B5"
song4: list[str] = ["B4", "E4", "G4", "G4", "A4", "B4", "E4",
          "B4", "E4", "G4", "G4", "A4", "C5", "B4",
          "E5", "G4", "G4", "A4", "B4", "C5", "D5",
          "C5", "B4", "C5", "E5", "D5", "C5", "C5",
          "B4", "B4", "E5", "E4", "G4", "G4", "A4",
          "B4", "B4", "B4", "C5", "E5", "A5", "E5",
          "C5", "A4", "E5", "D5", "C5", "B4"]


singer = Singer.from_string(lowest_note, highest_note)
song: Song = [Note.from_string(x) for x in song4]
can_sing_song = singer.can_sing_song(song)

print(can_sing_song)