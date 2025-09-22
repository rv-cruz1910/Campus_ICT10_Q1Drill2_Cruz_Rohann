from js import Element

def generate_message():
    # Get input values
    name = Element("name").element.value
    age = Element("age").element.value
    school = Element("school").element.value

    
    message = "Student Profile:\n"
    message += "Name   : " + name + "\n"
    message += "Age    : " + age + "\n"
    message += "School : " + school + "\n\n"
    message += "Thank you, " + name + "! Welcome aboard."

   

    Element("output").element.innerText = message
