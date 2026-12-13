from pyscript import document

def check(event):
    user_input = document.getElementById("gas-input").value
    result = document.getElementById("result")

    noble_gases = {
        "He": ["Helium", 2, 4.0026],
        "Ne": ["Neon", 10, 20.180],
        "Ar": ["Argon", 18, 39.948],
        "Kr": ["Krypton", 36, 83.798],
        "Xe": ["Xenon", 54, 131.293],
        "Rn": ["Radon", 86, 222],
        "Og": ["Oganesson", 118, 294]
    }

    if user_input in noble_gases:
        element = noble_gases[user_input]

        result.innerHTML = (
            "<b>Element Symbol:</b> " + user_input + "<br>" +
            "<b>Element Name:</b> " + element[0] + "<br>" +
            "<b>Atomic Number:</b> " + str(element[1]) + "<br>" +
            "<b>Atomic Mass:</b> " + str(element[2])
        )
    else:
        result.innerHTML = "This is not a Noble Gas"

document.getElementById("check-btn").onclick = check