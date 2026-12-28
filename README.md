# A Python Package for Ease-of-use Uncertainty Propagation
# Header

## Why this exists

This i Python school-made package that makes it easier to use the numpy functions
Like normal, poisson ect

It allows to make simulations, of big samples disturbutions 

## Installation
You need python 3.10 and numpy 2.5.4

In the terminal you need to do :
```bash
git clone https://github.com/VitusKU/AnExcellentPackage.git 
cd AnExcellentPackage
conda activate "your chossen envoriment "
pip install .
```
Now you can use the package, remmember to make the pip install while you are inside the folder you cloned, it is important that it have the file: pyproject.toml

## Main API
Every inputs is to propagate function is a subclass of "RandomInput", which all have the method of "sample(rng)"

Input Types: 
- Constant(value) | Retruns the same value
- Empirical(values) | Returns a random number from observations 
- ExcellentModel(function) | Use function of rng, which stand for random geneartion, which is from numpy
- Normal(mean, std) | Normal distribution 
- Poisson(parameter) | Poisson distribution
- Uniform(parameter, uncetarny) | Uniform distribution

propagate(inputs, n_samples = 10_000)
Propagate have n_samples so each default does it 10_000 times, returns an list of each. 

# your example ...
```python
import AnExcellentPackage as ap
import numpy as np
inputs = [
    ap.Normal(1.5, 1),
    ap.Poisson(1)
]

sample_normal, sample_Poisson = ap.propagate(inputs)

R_mean = np.mean(sample_normal)
R_std = np.std(sample_normal)

P_mean = np.mean(sample_Poisson)

print(f"Normal: {R_mean: 2f} ± {R_std:.2f}")
print(f"Poisson: {P_mean: 2f} ")
## It will change a little bit everytime it is being used 
# But it can look something like this:
# Normal: 1.50 ± 0.99
# Poisson: 1.00
```