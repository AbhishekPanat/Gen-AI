x = "global" # global scope

def outer():
    x = "enclosing" # enclosing scope for inner block

    def inner():
        x = "local" # local scope that will be accesible inside ur inner()
        print(x)

    inner()
    print(x)

outer()
print(x)