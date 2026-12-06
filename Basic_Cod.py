def shout(func):
    def wrapper(*args, **kwargs):
        message = func(*args, **kwargs)
        return message.upper()
    return wrapper

def whisper(func):
    def wrapper(*args, **kwargs):
        message = func(*args, **kwargs)
        return message.lower()
    return wrapper



@shout
def introduce(name, age):
    return f"Hello, my name is {name} and I am {age} years old."


@whisper
def secret(name, age):
    return f"Hello, my name is {name} and I am {age} years old."

if __name__ == "__main__":
    print(introduce("Alice", 30))
    print(secret("Bob", 25))