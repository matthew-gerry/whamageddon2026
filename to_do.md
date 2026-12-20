
To-do list:
- ~~Build the player and group name keys (to remain private; not to be committed) and configure code so names can be merged into the datasets if the keys are present.~~
- ~~Update the code to handle multi-person elimination events (redefine ranker, update timeline plot)~~
- Working with the dummy data:
    - ~~Visualize the game results.~~
        - ~~Incorporate external events into the elimination timeline (e.g. Rockefeller tree lit at 10 pm on December 2nd).~~
    - ~~Derive and plot the empirical the survival time and _Wham!_-time distribution functions.~~
    - ~~Model the game as a three-state Markov-modulated elimination process.~~
        - ~~Derive the individual hazard based on imposed values for the characteristic timescale to transition from the "danger" to "safe" state~~.
        - ~~Visualize the fit of the survival time estimates to the empirical data~~.
    - ~~Disregarding _Wham!_-time statistics, conduct some overall aggregations pertaining to delivery method and location to get a picture of how they compare.~~
    - ~~Develop _Wham!_ forecaster: create a function to sample the survival probability function, constrained to time values greater than 24 days, to predict would-be elimination events for the surviving players, were the game to hypothetically continue~~.


- Late December: run the analysis with the real data from the game results.
- Readjust plots (e.g. locations of annotations) for readability once we have the final data.
- Write the README with figures summarizing the findings.