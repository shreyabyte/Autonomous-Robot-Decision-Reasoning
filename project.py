import random
import matplotlib.pyplot as plt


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
                trials = get_positive_int("Enter number of trials: ")
                strategy = input("Enter a Strategy- Switch or Stay?: ").strip().lower()

                if strategy not in ["switch", "stay"]:
                    print("Invalid strategy, please enter switch or stay")
                    continue

                win_rate = monty_hall_simulation(trials, strategy)
                print(f"Win rate: {win_rate:.1%}")

                stay_value = monty_hall_simulation(trials, "stay") * 100
                switch_value = monty_hall_simulation(trials, "switch") * 100

                # Visualize win rates for stay and switch strategies.
                plt.bar(
                    ["Stay", "Switch"],
                    [stay_value, switch_value],
                    color=["steelblue", "tomato"],
                )
                plt.title("Charging Station Selection: Monty Hall Simulation")
                plt.ylabel("Win Rate (%)")
                plt.ylim(0, 100)
                plt.axhline(
                    y=66.7,
                    color="gray",
                    linestyle="--",
                    linewidth=0.8,
                    label="Theoretical Switch (66.7%)",
                )
                plt.axhline(
                    y=33.3,
                    color="gray",
                    linestyle=":",
                    linewidth=0.8,
                    label="Theoretical Stay (33.3%)",
                )
                plt.legend()
                plt.savefig("monty_hall_chart.png")
                plt.close()
                print("Chart saved as monty_hall_chart.png")

            case "2":
                trials = get_positive_int("Enter number of trials: ")
                group_size = get_positive_int("Enter Group Size: ")

                collision_prob = birthday_paradox_simulation(group_size, trials)
                print(f"Collision probability: {collision_prob:.1%}")

                sizes = range(1, 51)
                probs = [birthday_paradox_simulation(size, 500) for size in sizes]

                # Plot collision probability as group size grows.
                plt.plot(sizes, probs, color="steelblue")
                plt.title("Robot Collision Analysis: ID Collision Probability vs Group Size")
                plt.xlabel("Number of Robots")
                plt.ylabel("Collision Probability")
                plt.ylim(0, 1)
                plt.axvline(
                    x=23,
                    color="tomato",
                    linestyle="--",
                    linewidth=0.8,
                    label="23 robots (~50% collision)",
                )
                plt.legend()
                plt.savefig("birthday_paradox_chart.png")
                plt.close()
                print("Chart saved as birthday_paradox_chart.png")

            case "3":
                prior = get_probability("Enter prior probability (0-1): ")
                sensitivity = get_probability("Enter Sensitivity (0-1): ")
                specificity = get_probability("Enter Specificity (0-1): ")

                posterior = bayes_update(prior, sensitivity, specificity)
                print(f"Prior: {prior:.1%}")
                print(f"Posterior: {posterior:.1%}")

                # Show how prior belief updates after a detection result.
                plt.bar(["Prior", "Posterior"], [prior, posterior])
                plt.title("Obstacle Detection: Belief Update")
                plt.ylabel("Probability")
                plt.ylim(0, 1)
                plt.savefig("bayes_chart.png")
                plt.close()
                print("Chart saved as bayes_chart.png")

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


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
            if value <= 0:
                print("Please enter a positive number")
                continue
            return value
        except ValueError:
            print("Invalid input, please enter a number")

def get_probability(prompt):
    while True:
        try:
            value=float(input(prompt))
            if value<0 or value>1:
                print("Please enter a probability value between 0 and 1")
                continue
            return value
        except ValueError:
            print("Invalid input, please enter a number")

if __name__ == "__main__":
    main()