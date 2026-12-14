def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(
            f"ფუნქცია '{func.__name__}' გამოიძახეს {wrapper.calls}-ჯერ."
        )
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


# --- გამოყენების მაგალითი ---


@count_calls
def say_hello(name):
    return f"გამარჯობა, {name}!"


print(say_hello("გიორგი"))
print(say_hello("ანა"))

print(f"სულ გამოძახებები: {say_hello.calls}")

