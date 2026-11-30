def validate_roll(roll):
    return roll.isdigit() and int(roll) > 0

def validate_name(name):
    return name.strip() != "" and name.replace(" ", "").isalpha()

def validate_marks(marks):
    return 0 <= marks <=100

