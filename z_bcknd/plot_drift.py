import matplotlib.pyplot as plt

def plot_attack(original, attacked, attack_index, title):

    plt.figure(figsize=(8,6))

    # original
    plt.plot(
        original["longitude"],
        original["latitude"],
        color='blue',
        alpha=0.3,
        label="Original Route"
    )

    # attacked
    plt.plot(
        attacked["longitude"],
        attacked["latitude"],
        color='red',
        linestyle='--',
        linewidth=2,
        label="Attacked Route"
    )

    # attack start
    plt.scatter(
        attacked.iloc[attack_index]["longitude"],
        attacked.iloc[attack_index]["latitude"],
        color='green',
        s=80,
        label="Attack Start"
    )

    plt.title(title)
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")

    plt.legend()
    plt.grid()
    plt.show()