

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
    def sample(self, rng: np.random.Generator) -> float:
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

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng)

class Normal(RandomInput): 

    def __init__(self, mean: float, std: float) -> None:
        self.mean = mean 
        self.std = std 
    def sample(self, rng: np.random.Generator) -> float:
        return rng.normal(self.mean, self.std)
class Poisson(RandomInput): 
    def __init__(self, paparameter:float) -> None:
        self.paparameter = paparameter
    def sample(self, rng: np.random.Generator) -> float:
        return rng.poisson(self.paparameter)
class Uniform(RandomInput): 
    def __init__(self, parameter:float, uncertainty:float) -> None:
        self.parameter = parameter
        self.uncertainty = uncertainty
    def sample(self, rng: np.random.Generator) -> float:
        return rng.uniform(self.parameter, self.uncertainty)
#propagate function takes it everything from the classes 
def propagate(inputs: list[RandomInput], n_sample: int = 10_000) -> list[float]:
    """Function Porpagate
        Arguments are from classes.
        Which also have the type of function
        n_sample are still on default 
        Returning a list
        """
    
    rng = np.random.default_rng()
    sample = []
    for random_input in inputs:
        sample.append(np.array([random_input.sample(rng) for _ in range(n_sample)]))
    return(sample) 

#check if the x and y cordinates are inside the radius. 
def ifInside(x : float, y:float, radius:float):
    return x**2 + y**2 <= radius**2


