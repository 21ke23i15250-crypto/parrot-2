class Parrot:
      species = "bird"
      def __init__(self , name, age):
              self.name = name 
              self.age = age

      def sing(self):
            print(f"{self.name} is singing a beautiful song")

      def dance(self):
            print(f"{self.name} is dancing happily")

parrot1 = Parrot("Polly", 2)
parrot2 = Parrot("kiwi" , 1)

print("Parrot species:", parrot1.species)

print(f"Parrot1 name: {parrot1.name}, Age: {parrot1.age}" )
print(f"Parrot1 name: {parrot2.name}, Age: {parrot2.age}" )

parrot1.sing()
parrot1.dance()
parrot2.sing()
parrot2.dance()