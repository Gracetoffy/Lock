import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

notes_data = [
    {"name": "C", "tag": "major", "octave": 4, "duration": 0.5},
    {"name": "D", "tag": "minor", "octave": 3, "duration": 1.0},
    {"name": "A", "tag": "major", "octave": 2, "duration": 1.4},
    {"name": "B", "tag": "minor", "octave": 4, "duration": 0.5},
    {"name": "E", "tag": "major", "octave": 1, "duration": 1.8},
    {"name": "F", "tag": "minor", "octave": 3, "duration": 1.04},
]

df = pd.DataFrame(notes_data)
signal = np.random.uniform(0, 1, 100)

note_x= [note["name"] for note in notes_data]
duration_y = [note["duration"] for note in notes_data]
ocatave = [note["octave"] for note in notes_data]

plt.figure()
plt.bar(note_x, duration_y)
plt.xlabel("note names")
plt.ylabel("duration")
plt.title("Note Durations")
plt.savefig("bar_chart.png")
plt.show()
plt.close()

plt.figure()
plt.scatter(ocatave,duration_y)
plt.xlabel("octave")
plt.ylabel("duration")
plt.title(" Octave Durations")
plt.savefig("scatter_plot.png")
plt.show()
plt.close()

plt.figure()
plt.plot(signal)
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.title("Audio signal")
plt.savefig("signal_plot.png")
plt.show()
plt.close()

