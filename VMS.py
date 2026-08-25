#Inheritance in OOP
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        
    def Start(self):
      print(f"{self.brand} {self.model} has started") 
      
    def Stop(self):
          print(f"{self.brand} {self.model} has stopped") 
          
    def display_info(self):
              print(f'Brand: {self.brand}')
              print(f'Model: {self.model}')
              print(f'Year of Manufacture: {self.year}')
   
class Car(Vehicle):
  def __init__(self, brand, model, year,number_of_doors):
       super().__init__(brand, model, year)
       self.number_of_doors=number_of_doors
       
  
  
  def display_info(self):
        super().display_info()
        print(f'Number of Doors: {self.number_of_doors}')
        
  def drive(self):
         print(f"My Dad is driving a {self.brand} {self.model}") 
        
        
Car001 = Car("Subaru", "Forester", 2019, 5)
print("--- Car Details ---")
Car001.display_info()

print("\n--- Car Actions ---")
Car001.Start()
Car001.Stop()
Car001.drive()

class Motorcycle(Vehicle):
  def __init__(self, brand, model, year,engine_cc):
       super().__init__(brand, model, year)
       self.engine_cc=engine_cc
       
  def display_info(self):
        super().display_info()
        print(f'The Engine capacity is: {self.engine_cc}')
  def ride(self):
              print(f"{self.brand} {self.model} is being ridden") 
        
Boda1=Motorcycle("Bajaj","Boxer",2020,"300cc")
print("--- Motorcycle Details ---")
Boda1.display_info()

print("\n--- Motorcycle Actions ---")
Boda1.ride()


      
