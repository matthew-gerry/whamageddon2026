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


### 3. Markov-modulated elimination process
This is my favourite one. Rather than trying to fit the hazard to a sinusoid, which I find clunky, we assume each individual stochastically switches between a "safe" state $\mathcal{S}$ (characteristized by conditions in which there is no risk of hearing _Last Christmas_, e.g. at home the radio and tv off, social media not open), and a "danger" state $\mathcal{D}$ (conditions in which the invidual is exposed to potential _Wham!_, e.g., in the car with the radio on, or scrolling TikTok). The elimination process is characterized once again by a constant hazard $\lambda$, but now, only for individuals in state $\mathcal{D}$. We can think of this as a three-state Markov process with elimination represented by an absorbing state $\mathcal{X}$:
```math
\mathcal{S} \xrightleftharpoons[\beta]{\alpha} \mathcal{D} \xrightarrow{\lambda} \mathcal{X},
```
leaving us with three parameters to fit: $\alpha$, $\beta$, and $\lambda$.

It would be a fair point to argue that transitions between $\mathcal{S}$ and $\mathcal{D}$ are not Markovian. I will help this a little bit by just removing the night from the analysis (not counting time between, say, 1 am and 8 am, towards survival times). It's still not a great assumption, though I argue TikTok/social media makes this assumption more true than it used to be--phone pickups can feel pretty random. Maybe someday I'll try fitting wait times for these transitions to gamma distributions or something, but this is getting pretty complicated as it is and I feel like we're flirting pretty heavily with the boundaries of tractability, especially given the data I'm expecting to get.

The populations of the non-absorbing states evolve according to the master equation
```math
\frac{d}{dt} \begin{pmatrix} p_{\mathcal{S}}(t) \\ p_{\mathcal{D}}(t) \end{pmatrix} = \underbrace{ \begin{pmatrix} -\alpha & \beta \\ \alpha & -(\beta+\lambda) \end{pmatrix} }_{Q} \begin{pmatrix} p_{\mathcal{S}}(t) \\ p_{\mathcal{D}}(t) \end{pmatrix}.
```
Note that the operator $Q$ does not preserve probability, as the population gradually builds up in the absorbing state. Assuming that everyone begins in the safe state on the morning of day 1, we have an initial condition, and can solve for the populations $p_\mathcal{S}(t)$ and $p_\mathcal{D}(t)$ by taking the matrix exponentatial. From here, we obtain the survival probability,
```math
S(t; r_1,r_2) = p_\mathcal{S}(t) + p_\mathcal{D}(t) = \frac{r_2e^{-r_1t} - r_1e^{-r_2t}}{r_2 - 2_1},
```
where $r_1$ and $r_2$ are the eigenvalues of $Q$:
```math
r_{1,2} = \frac{\alpha+\beta+\lambda\pm\sqrt{(\alpha+\beta+\lambda)^2-4\alpha\lambda}}{2}.
```

Also, the probability to be eliminated at time $t$ is the time derivative of the population of $\mathcal{X}$, which is also the negative of the time derivative of $S(t)$:
```math
f(t; r_1,r_2) = \lambda p_{\mathcal{D}}(t) = \frac{r_1r_2}{r_2 - r_1}{e^{-r_1t} - e^{-r_2t}}.
```

The likelihood is then constructed in the usual way, with $N_{24}$ factors of the wait time distribution at elimination times, $f(t_i)$, and $N_0-N_{24}$ factors of the survival probability at the end of day 24. The resulting log-likelihood for the model parameters is
```math
\mathcal{l}(\alpha, \beta, \lambda) = \sum_{i=1}^{N_{24}}\log f(t_i; r_1,r_2) + (N_0 - N_{24})\log S(t=24; r_1,r_2)
```

This problem is underdetermined; the maximmum likelihood estimation here can only get us optimal values of $r_1$ and $r_2$. Given the initial condition that everyone starts in the safe state, the eigenvalues are related to the model parameters via
```math
\begin{aligned} r_1 + r_2 &= \alpha + \beta + \lambda \\ r_1r_2 &= \alpha\lambda.\end{aligned}
```
To get around this, I'd be willing to impose a value for $\beta$, obtained by asking the question, "Once in a state in which you are potentially exposed to hearing _Last Christmas_, what is the characteristic time to remain in that state before leaving?". E.g., what is the characteristic duration of a car ride, a visit to a store, or a TikTok viewing session? I'd pin it at something like 15-30 min to start, and go from there. A more sophisticated approach might be to try to optimize this value for the quality of the overall fit of the estimated survival probability function to the data.

The great thing about this approach, in contrast to approach (1), is the changed meaning of $\lambda$: it is now literally the rate at which _Last Christmas_ plays (be that on the radio, social media, etc.), so from the data we collect, we can literally figure out how much this song is playing during the month of December, whether we're listening or not.


## Delivery-method based heterogeneity
- Filter the dataset by delivery method of the fatal blow; assess whether each separate delivery method is better modelled as a linear pure-elimination process or a process with weekly periodicity.
- Roll up to the weekly level, assess whether each delivery method's share of the eliminations evolved throughout the month. Attempt to explain this through external factors, such as the tendencies of radio stations to play certain songs earlier vs. later in the month, etc.
- Building on the Markov-modulated elimination process approach, filtering by delivery method will allow us to get a more fine-grained picture of _Wham!_-prevalence across different modes. We can, for instance, carry out the fit once only for those eliminated by car radios, and again for those eliminated only by TikTok, and see how the individual hazard differs in each case. The hope is to zero in on a measure of literally how often this song plays/the definitive characteristic timescale over which you should expect to hear it, dependent on how what you're listening to!


## Hypothetical elimination forecasting
- Based on the model deemed most accurate for capturing the _Wham!_-time statistics, sample the distribution for $t>24$ days, and combine with delivery-method aggregations to forecast hypothetical elimination events for the unwhammed players, if the game were to continue on for longer.
