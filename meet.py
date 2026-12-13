from pyscript import document
import random

def send(event):
    activities = ["Fishing", "Crocheting", "Singing", "Dancing", "Drawing", "Cooking", "Reading", "Photography", "Gardening"]

    choices = random.sample(activities, 3)

    result = "That is very nice! I would recommend:<br>"

    for activity in choices:
        result += activity + "<br>"

    document.getElementById("recommendations").innerHTML = result

document.getElementById("send-btn").onclick = send