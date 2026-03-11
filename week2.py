import pandas as pd 
import json 
import numpy as np 
from matplotlib import pyplot as plt
from collections import Counter

with open("note_info.json","r") as file:
    data = json.load(file)

df= pd.DataFrame(data)
df.dropna(inplace=True)
df["long_note"]= df["properties"].apply(lambda x: x["duration"]>=1.0)
df["label"] = df["properties"].apply(lambda x: "high" if x["octave"]>=3 else "low")



name_x =[note["name"] for note in data]
duration_y =[note["duration"] for note in df["properties"]]
octave_x = [note["octave"] for note in df["properties"]]
signal = np.random.uniform(0,1,100)

all_tags=[tag for tags in df["tag"] for tag in tags]
tag_counts= Counter(all_tags)
Most_commmon_tag = tag_counts.most_common(1)[0][0]

Total_note=len(name_x)
Average_duration = pd.Series(duration_y).mean()
print("Total_note_name:",Total_note)
print("Average:",Average_duration)
print("Most common tag:",Most_commmon_tag)




plt.figure()
plt.bar(name_x,duration_y)
plt.title("Note name durations")
plt.xlabel("note name")
plt.ylabel("duration")
plt.savefig("bar_chart.png")
plt.show()
plt.close()

plt.figure()
plt.scatter(octave_x,duration_y)
plt.title("Octave durations")
plt.xlabel("Octave value")
plt.ylabel("duration")
plt.savefig("scatter_plot.png")
plt.show()
plt.close()


plt.figure()
plt.plot(signal)
plt.title("Audio")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.savefig("line_graph.png")
plt.show()
plt.close()