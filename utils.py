from random import randrange


def random_id():
    """Generate a random 8-digit unique identifier.

    Returns:
        int: A random integer between 10000000 and 99999999 (inclusive).
    """
    return randrange(10000000, 99999999)
