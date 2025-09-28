class cars:

    def __init__(self,max_speed,mileage):
            
        self.max_speed=max_speed
        self.mileage=mileage
    
model1x= cars (240,18)

print("The max speed of the car is",model1x.max_speed,"kmph and mileage is",model1x.mileage,"kmpl")