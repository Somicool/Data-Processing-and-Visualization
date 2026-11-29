import sys
import requests
import matplotlib.pyplot as plt


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else "https://api.example.com/scores"
    data = requests.get(url, timeout=10).json()

    names = [s["name"] for s in data]
    scores = [s["score"] for s in data]
    average = sum(scores) / len(scores)
    print(f"Average score: {average:.2f}")

    plt.bar(names, scores)
    plt.axhline(average, color="red", linestyle="--", label=f"Average {average:.1f}")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.title("Test Scores")
    plt.legend()
    plt.tight_layout()
    plt.savefig("scores.png")
    plt.show()


if __name__ == "__main__":
    main()
