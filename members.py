
from pyscript import document, when

grade7 = {"Luisito Balajadia", "Bianca Franco"}
grade8 = {"Winmhar Salazar", "Caitlyn Garcia"}
grade9 = {"Angelina Cristobal", "Bong Alegrid"}
grade10 = {"Ruel Roque", "Roselle Sarmiento"}

members = grade7.union(grade8, grade9, grade10)

def show_members():
    result = ""

    for name in sorted(members):
        if name in added_members:
            result += f"<li><b>{name}</b></li>"
        else:
            result += f"<li>{name}</li>"

    document.querySelector("#results").innerHTML = (
        "<ul>" + result + "</ul>"
        + f"Total Members: {len(members)}"
    )

added_members = set()

@when("click", "#add_button")
def add_member(event):
    first = document.querySelector("#first_name").value.strip()
    last = document.querySelector("#last_name").value.strip()

    if first and last:
        new_member = first + " " + last

        members.add(new_member)
        added_members.add(new_member)

        show_members()

        document.querySelector("#first_name").value = ""
        document.querySelector("#last_name").value = ""

show_members()