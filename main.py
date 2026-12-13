from pyscript import document

club_members = ["Lacey Aguilar", "Lucas Tanglao", "Raji Santos", "Loriz Santos"]

def verify_candidate(e):
    first = document.getElementById("first_name").value.strip()
    last = document.getElementById("last_name").value.strip()
    full_name = f"{first} {last}"

    is_member = full_name in club_members

    messages = {
        True: f"Congratulations {full_name}! You have been accepted into the Glee club ✨",
        False: f"Sorry {full_name}, you did not get accepted"
    }

    document.getElementById("result").innerHTML = messages[is_member]