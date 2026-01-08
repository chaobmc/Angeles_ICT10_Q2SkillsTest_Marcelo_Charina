from pyscript import document

clubs = {
    "Robotics Club": {
        "Description": "Design, build, and program robots for competitions.",
        "Meeting Time": "Every Tuesday 3:45–5:30 PM",
        "Location": "Computer Lab",
        "Advisor": "Ms. Pasco",
        "Number of Members": 18,
        "Category": "Academic"
    },
    "Science Club": {
        "Description": "Conduct experiments and science projects.",
        "Meeting Time": "Every Wednesday 4:00–5:30 PM",
        "Location": "Science Lab",
        "Advisor": "Mr. Santos",
        "Number of Members": 20,
        "Category": "Academic"
    },
    "Art Club": {
        "Description": "Explore painting, drawing, and other arts.",
        "Meeting Time": "Every Friday 2:00–4:00 PM",
        "Location": "Art Room",
        "Advisor": "Ms. Cruz",
        "Number of Members": 15,
        "Category": "Creative"
    }
}

def show_club_info(event=None):
    selected = document.getElementById("club-select").value
    info = clubs.get(selected)

    if info:
        text = f"{selected}\n"
        for key, value in info.items():
            text += f"{key}: {value}\n"
        document.getElementById("club-info").innerText = text
    else:
        document.getElementById("club-info").innerText = "No information available."
