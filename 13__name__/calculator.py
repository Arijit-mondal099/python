print("Module name:", __name__)

add = lambda x, y: x + y
sub = lambda x, y: x - y
div = lambda x, y: x / y

def main():
    # testing functionalitys
    print(add(10, 5))
    print(sub(10, 5))
    print(div(10, 5))
    
if __name__ == "__main__":
    main()
