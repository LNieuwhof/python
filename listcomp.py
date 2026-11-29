numbers = {"a": 10, "b": 25, "c": 5, "d": 40}

result = {
    key: value
    for key, value in numbers.items()
    if key != "c"
}

print(result)