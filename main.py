def is_bulky(width: float, height: float, length: float) -> bool:
    if width * height * length >= 1_000_000:
        return True
    
    if width >= 150 or height >= 150 or length >= 150:
        return True
    
    return False


def is_heavy(mass: float) -> bool:
    return mass >= 20


def sort(
        width: float, 
        height: float, 
        length: float, 
        mass: float
) -> str:
    if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
        raise ValueError("All units must be greater than zero")

    # If logic becomes more complex, just change the function
    package_heavy = is_heavy(mass)
    package_bulky = is_bulky(width, height, length)

    if package_heavy and package_bulky:
        return "REJECTED"
    elif package_heavy or package_bulky:
        return "SPECIAL"
    return "STANDARD"


print(sort(10, 10, 10, 5))
print(sort(50, 100, 20, 30))
print(sort(100, 100, 100, 200))
