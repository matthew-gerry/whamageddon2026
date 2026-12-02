# Analysis brainstorm
Various ideas for different ways to probe the Whamageddon data.


## _Wham!_-time statistics: individual hazard estimation
### 1. Linear pure-elimination process
Baseline model: assume that elimination events are independent of one another and independent of other features like delivery method, player subgroup, etc. Each individual is subject to a constant, uniform personal elimination hazard $\lambda$.

A) Estimate the survival probability as the proportion of remaining players after $t$ days. This requires rolling up the elimination timeline to daily totals:\
```math
\hat{S}(t) = \frac{N(t)}{N_0}
```

- Fit to exponential decay, inferring individual hazard as well as goodness of fit; a strong fit supports validity of the assumption of an LPEP.
```math
\hat{S}(t) \sim e^{-\lambda t}
```
- Derive half-life based on fit parameters and investigate how reliably it corresponds to the actual elimination of half remaining players.

B) LPEP with right censoring: explicitly incorporate contributions to the likelihood function, $L(\lambda)$, from individuals who survived until the end of December 24th. Here we do not roll up to daily; almost minute-level precision in the elimination times is preserved by reporting time in days, but keeping three places after the decimal.
- Specifically, supposing $N_{24}$ out of the total $N_0$ players are eliminated after December 24th (total time $T=24$ days); for each of the remaining $N_0-N_{24}$ players, the likelihood of a personal hazard $\lambda$ is scaled by a factor of $\exp[-24\lambda]$, in addition to the product of values of the _Wham!_-time distribution at the moment of elimination for each eliminated player, $\lambda\exp[-\lambda t_i]$., resulting in the likelihood function,

```math
L(\lambda) = \lambda^{N_{24}}\exp\left[ -\lambda\left( \sum_{i=1}^{N_{24}}t_i + 24(N_0 - N_{24}) \right)\right].
```

- Maximizing the likelihood gives the estimate for the personal hazard
```math
\boxed{\hat{\lambda} = \frac{N_{24}}{\sum_{i=1}^{N_{24}}t_i + 24(N_0 - N_{24}) }. }
```

- Compare this MLE to the estimate derived from the survival probability fit.


### 2. Time-dependent personal hazard
Move away from the assumption of a constant personal hazard. Still assuming no causal relationship between elimination events for different players, fit the personal hazard to a function with weekly periodicity,
```math
\lambda(t) = \mu_0\exp\left[ A\cos\left( \frac{2\pi t}{7} + \phi \right) \right],
```
with fit parameters being the baseline hazard $\lambda_0$, the strength of weekly variation $A$, and the phase $\phi$.

- From this fit, determine the weekly peak, and compare to time-agnostic aggregations of the elimination timeline data showing distribution across weekdays.


## Delivery-method based heterogeneity
- Filter the dataset by delivery method of the fatal blow; assess whether each separate delivery method is better modelled as a linear pure-elimination process or a process with weekly periodicity.
- Roll up to the weekly level, assess whether each delivery method's share of the eliminations evolved throughout the month. Attempt to explain this through external factors, such as the tendencies of radio stations to play certain songs earlier vs. later in the month, etc.



## Hypothetical elimination forecasting
- Based on the model deemed most accurate for capturing the _Wham!_-time statistics, sample the distribution for $t>24$ days, and combine with delivery-method aggregations to forecast hypothetical elimination events for the unwhammed players, if the game were to continue on for longer.
