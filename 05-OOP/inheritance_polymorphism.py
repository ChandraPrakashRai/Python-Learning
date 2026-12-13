class Animal:
    def speak(self) -> str:
        return "Some animal sound"

class Dog(Animal):
    def speak(self) -> str:
        return "Bark"

class Cat(Animal):
    def speak(self) -> str:
        return "Meow"

def main():
    for animal in [Dog(), Cat(), Animal()]:
        print(animal.speak())

if __name__ == "__main__":
    main()
