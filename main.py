import json
import pandas as pd
import numpy as np


class Note:
    Note_num = 0 
    def __init__(self,name,tag, properties):
        self.name=name
        self.tag = tag
        self.properties = properties
        Note.Note_num += 1
    
    def noteInfo(self):
        props=[]
        for key,value in self.properties.items():
            prop = "{} = {}".format(key,value)
            props.append(prop)

        return "Note:{}, | Tag :{} | properties: {}".format(self.name, ", ".join(self.tag), ', '.join(props))
    def summary(self):
        return "Summary- Name :{},| Tags:{},| Properties:{}".format(self.name,len(self.tag),len(self.properties))
    def to_dict(self):
        return{
            "name":self.name,
            "tag":self.tag,
            "properties":self.properties

        }
 

    @classmethod
    def from_dict(cls,data):
        return cls(data["name"],data["tag"],data["properties"])






"""
note1 = Note("C", ["sharp", "major"], {"octave": 4, "duration": 0.5})
note2 = Note("D", ["minor"], {"octave": 3, "duration": 1.0})
note3 = Note("A", ["major"], {"octave": 2, "duration": 1.4})
note4 = Note("B", ["sharp"], {"octave": 4, "duration": 0.5})
note5 = Note("E", ["major"], {"octave": 1, "duration": 1.8})



dict_list= [note1.to_dict(), note2.to_dict(), note3.to_dict(),note4.to_dict(),note5.to_dict()]
try:
    with open("note_info.json", "w") as file:
        json.dump(dict_list, file,indent=4)
except Exception as e :
    print(e)
try:
    with open("note_info.json","r") as file:
        data=json.load(file)
        notes=[ Note.from_dict(item) for item in data]
        for note in notes:
            print(note.noteInfo())
except Exception as e:
        print(e)


df = pd.DataFrame(dict_list)
print(df)

filter_by_tag = df[df["tag"].apply(lambda tag:"major" in tag)]
filter_by_duration = df[df["properties"].apply(lambda props: props["duration"] > 1.0)]
print(filter_by_tag)
print(filter_by_duration)


all_tags =[tag for tags in df["tag"] for tag in tags]
most_common_tag = pd.Series(all_tags).value_counts().index[0]
print("Most common tag:", most_common_tag)

average_durattion = df["properties"].apply(lambda x: x["duration"]).mean()
print("Aerage duration",average_durattion)

signal = [np.random.uniform(0,1,100) for _ in notes]
all_signals = np.concatenate(signal)
print("Max singal value:", all_signals.max())



import pandas as pd

notes_data = [
    {"name": "C", "tag": "major", "octave": 4, "duration": 0.5},
    {"name": "D", "tag": "minor", "octave": 3, "duration": 1.0},
    {"name": "A", "tag": "major", "octave": 2, "duration": 1.4},
    {"name": "B", "tag": "minor", "octave": 4, "duration": 0.5},
    {"name": "E", "tag": "major", "octave": 1, "duration": 1.8},
    {"name": "F", "tag": "minor", "octave": 3, "duration": None},
]


df= pd.DataFrame(notes_data)
average_duration = df["duration"].mean()
df.fillna(average_duration,inplace=True)
tag_grp= df.groupby("tag")
average = tag_grp["duration"].mean()
df["long_note"]=df["duration"]>=1.0
df["label"]=df["octave"].apply(lambda x: "high" if x>= 3 else "low")
print(df)
print(average)"""

 