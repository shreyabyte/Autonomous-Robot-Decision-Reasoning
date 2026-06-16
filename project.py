import random


def main():
    while True:
        print("\n Welcome to AUTONOMOUS ROBOT REASONING SYSTEM !")
        print("1. Charging Station Selection")
        print("2. Robot Collision Analysis")
        print("3. Obstacle Detection")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ")
        
        match choice:
            case "1":
                trials=int(input("Enter number of trials: "))
                strategy = input("Enter a Strategy- Switch or Stay?: ").strip().lower()
                if strategy not in ["switch", "stay"]:
                    print("Invalid strategy, please enter switch or stay")
                    continue
                print(f"Win rate: {monty_hall_simulation(trials, strategy):.1%}")

            case "2":
                trials=int(input("Enter number of trials: "))
                group_size=int(input("Enter Group Size: "))
                print(f"Collision probability: {birthday_paradox_simulation(group_size, trials):.1%}")

            case "3":
                prior = float(input("Enter prior probability (e.g. 10 for 10%): ")) / 100
                sensitivity=float(input("Enter Sensitivity: "))
                specificity=float(input("Enter Specificity: "))
                print(f"Prior: {prior:.1%}")
                print(f"Posterior: {bayes_update(prior, sensitivity, specificity):.1%}")

            case "4":
                break

            case _:
                print("Invalid option, try again")
    
def monty_hall_simulation(trials, strategy):
    # Simulate the Monty Hall problem for 'trials' runs.
    # strategy: "stay" means keep initial choice, "switch" means switch after a non-winning door is revealed.
    wins = 0
    for _ in range(trials):
        doors = [1, 2, 3]
        # randomly choose which station is actually working
        working_station = random.choice(doors)
        # robot's initial (random) choice
        robot = random.choice(doors)

        # Host reveals a door that is neither the robot's choice nor the working station
        # This loop finds a door to reveal (a guaranteed non-working, non-chosen door).
        for door in doors:
            if door != robot and door != working_station:
                revealed = door
                break

        # If strategy is to switch, pick the remaining unopened door
        if strategy == "switch":
            for door in doors:
                if door != robot and door != revealed:
                    robot = door
                    break

        # Count a win when robot's final choice equals the working station
        if robot == working_station:
            wins += 1

    return wins / trials

def birthday_paradox_simulation(group_size, trials):
    # Estimate probability that at least two robots share the same ID (collision)
    # by random sampling. Each robot gets a random "day" in range 1..365.
    collisions = 0
    for _ in range(trials):
        ids = [random.randint(1, 365) for _ in range(group_size)]
        # convert to set to remove duplicates; if size shrinks, a collision occurred
        unique = set(ids)
        if len(ids) != len(unique):
            collisions += 1
    return collisions / trials

def bayes_update(prior, sensitivity, specificity):
    # Compute posterior probability using Bayes' theorem.
    # prior: P(condition)
    # sensitivity: P(test positive | condition) (true positive rate)
    # specificity: P(test negative | no condition) (true negative rate)
    # false positive rate = (1 - specificity)
    # Posterior P(condition | test positive) = (sensitivity * prior) /
    #    [ (sensitivity * prior) + (false_positive_rate * (1 - prior)) ]
    false_positive_rate = 1 - specificity
    numerator = sensitivity * prior
    denominator = numerator + false_positive_rate * (1 - prior)
    # protect against division by zero
    if denominator == 0:
        return 0.0
    posterior = numerator / denominator
    return posterior


if __name__ == "__main__":
    main()