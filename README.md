# Whamageddon 2026
A small project recapping the results from the December 2026 edition of Whamageddon!

For an explanation of Whamageddon, see the [Wikipedia page](https://en.wikipedia.org/wiki/Whamageddon).

For now, see the [brainstorm](./analysis_brainstorm.md) for an idea of where the project is headed.

To-do list:
- Build the player and group name keys (to remain private; not to be committed) and configure code so names can be merged into the datasets if the keys are present.
- Working with the dummy data:
    - Visualize the game results.
    - Derive and plot the empirical the survival time and _Wham!_-time distribution functions.
    - Model the game as a three-state Markov-modulated elimination process.
        - Derive the individual hazard based on imposed values for the characteristic timescale to transition from the "danger" to "safe" state.
        - Visualize the fit of the survival time estimates to the empirical data.
    - Re-fit the model with granularity at the delivery method-level, analyze how dynamics compare between the delivery methods.
    - Disregarding _Wham!_-time statistics, conduct some overall aggregations pertaining to delivery method to get a picture of how they compare.
    - Develop _Wham!_ forecaster: create a function to sample the survival probability function, constrained to time values greater than 24 days, to predict would-be elimination events for the surviving players, were the game to hypothetically continue.
