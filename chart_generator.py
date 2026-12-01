import matplotlib.pyplot as plt
import random

def create_skill_chart(skills):

    if not skills:
        return

    # Demo scores (baad me actual scoring se replace karenge)
    scores = [random.randint(60, 100) for _ in skills]

    plt.figure(figsize=(8,4))

    plt.bar(skills, scores)

    plt.ylim(0,100)

    plt.xlabel("Skills")
    plt.ylabel("Skill Score (%)")
    plt.title("Skill Strength")

    # Bar ke upar score dikhana
    for i, score in enumerate(scores):
        plt.text(i, score + 1, f"{score}%", ha="center", fontsize=9)

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("assets/skills_chart.png")

    plt.close()