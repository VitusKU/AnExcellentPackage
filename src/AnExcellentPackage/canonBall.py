

from collections.abc import Callable
from typing import Any
import numpy as np

#The propageted function, with speed and angle for the canonball example
def R_sample(theta: list [float], v:list [float], g : float) -> list[float]:
    return v**2 / g * np.sin(2 * theta)
#Number of photons pairs calculated
def phtonsPair(n):
    return n * (n - 1)/2
#Could be the new variable of change but for now a constant, returns an array 
class RandomInput:
    def sample(self, rng: np.random.Generator) -> Any:
        ...

class Constant(RandomInput):
    def __init__(self, value: float) -> None:
        self.value = value
    def sample(self) -> float:
        return self.value 
class Empirical(RandomInput):
    def __init__(self, value: list[float]) -> None:
        self.value = value 
    def sample(self, rng: np.random.Generator) -> float:
        return rng.choice(self.value)
#This takes and propagate everyting, 
#This is also a subclass 
class ExcellentModel(RandomInput):
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model 

    def sample(self, rng: np.random.Generator) -> Any
        return self.model(rng)

class Normal: 

    def __init__(self, mean: float, std: float) -> None:
        self.mean = mean 
        self.std = std 
    def sample(self, rng: np.random.Generator) -> float:
        return rng.normal(self.mean, self.std)
class Poisson: 
    def __init__(self, paparameter:float) -> None:
        self.paparameter = paparameter
    def sample(self, rng: np.random.Generator) -> float:
        return rng.poisson(self.paparameter)
class Uniform: 
    def __init__(self, parameter:float, uncertainty:float) -> None:
        self.parameter = parameter
        self.uncertainty = uncertainty
    def sample(self, rng: np.random.Generator) -> float:
        return rng.uniform(self.parameter, self.uncertainty)

def propagate(inputs: list[tuple], n_samples: int = 10_000) -> list[float]:
    
    
    """
    Function Propagate 
        Propagate parameters into different disturbtion methods 
        Arg:
        Inputs: list[tuple], can be a tuple of one or two parameters wich is both integer and floats 
        n_samples: int default = 10_000 how big you want your return to be 
        Returns:
            An array of each inputs tuple list it gets.

        Example
        
        inputs = [
            ("normal", 1, 1),
            ("normal", 0.4, 0)
        ]

        sample1, sample2 = propagate(inputs)

    
    """
    sumSamples = []
    #The thing is split up into two different methods. One whit the normal disturbution and the other with the possion 
    for Method, *params in inputs:
        
        rng = np.random.default_rng()
        if(Method == "normal"):
            parameter, uncertaintyParameter = params
            sample = rng.normal(loc = parameter, scale = uncertaintyParameter, size=n_samples)
        elif(Method == "possion"):
            (parameter,) = params
            sample = rng.poisson(lam = parameter, size = n_samples)
        elif(Method == "constant"):
            (parameter,) = params
            sample = parameter
        elif (Method == "empirilcal"):
            (parameter,) = params
            sample = rng.choice(a = parameter, size = n_samples)
        elif(Method == "uniform"):
            parameter, uncertaintyParameter = params
            sample = rng.uniform(low=parameter,high= uncertaintyParameter, size = n_samples)
        else:
            print("Method did not match any of the type")
        sumSamples.append(sample)
    return sumSamples 
#check if the x and y cordinates are inside the radius. 
def ifInside(x : float, y:float, radius:float):
    return x**2 + y**2 <= radius**2


