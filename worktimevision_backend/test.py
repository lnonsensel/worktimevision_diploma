import random

import numpy as np
from dataclasses import dataclass, field
import time
@dataclass
class Activity:
    time_start: int
    time_end: int = None
    label: int = 0
    boxes: list = field(default_factory=list)
random.seed(5)

def generate_evals():
    evals = {}
    start_time = int(time.time())
    cur_label = 1
    for i in range(10000):
        boxes = []
        labels = []
        scores = []
        for k in range(random.randint(0, 10)):
            x1 = random.randint(0,720)
            x2 = random.randint(x1, 720)
            y1 = random.randint(0,1280)
            y2 = random.randint(y1, 1280)
            boxes.append([x1,y1,x2,y2])
            labels.append(cur_label)
            scores.append(random.random())
        cur_label = cur_label if random.random() < 0.9 else random.randint(1,4)
        evals[start_time+i] = [boxes, labels, scores]

    return evals

# print(generate_evals())

def get_activities():
    activities = []
    cur_activity = None
    score_min = 0.7
    evals = generate_evals()
    change_activity_rate = 0
    for timest, data in evals.items():
        data = [(box, label, score) for box, label, score in zip(*data) if score > score_min]
        mean_label = round(np.mean([i for _,i,_ in data])) if len(data) != 0 else 0
        boxes = [i for i,_,_ in data]
        if cur_activity is None:
            cur_activity = Activity(time_start=timest, label=mean_label, boxes=boxes)
        else:
            if cur_activity.label == mean_label:
                if mean_label != 0:
                    cur_activity.boxes.extend(data[0])
                change_activity_rate = 0
            elif change_activity_rate >= 10:
                cur_activity.time_end = timest
                activities.append(cur_activity)
                cur_activity = None
            else:
                change_activity_rate += 1
    if cur_activity is not None:
        cur_activity.time_end=timest
        activities.append(cur_activity)
    return activities

get_activities()