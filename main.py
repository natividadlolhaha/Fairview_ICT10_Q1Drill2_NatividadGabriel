from js import document

def generate_profile(event):
    # Get input values
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value
    hobby = document.getElementById("hobby").value

    profile = f"""
📘 Student Profile
Name\t: {name}
Age\t: {age}
School\t: {school}
Hobby\t: {hobby}

📝 Notes:
{name} is currently {age} years old and studies at {school}.
This person enjoys {hobby} and is super duper flippin holy cool.
"""
    document.getElementById("output").innerText = profile
