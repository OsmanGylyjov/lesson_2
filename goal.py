import os

FILENAME = "goals.txt"

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("⚠️  Error: The goal cannot be left blank.")

def goal_exists(choice, goals):
    if 1 <= choice <= len(goals):
        return True
    print(f"❌ Error: Goal #{choice} does not exist. (Range: 1-{len(goals)})")
    return False

def save_to_file(goals):
    with open(FILENAME, "w") as f:
        for goal in goals:
            f.write(goal + "\n")

def load_goals():
    if not os.path.exists(FILENAME):
        print("✨ No goal file found. Let's set your 5 initial goals! ✨")
        goals_list = [f"[ ] {get_non_empty_input(f'🎯 Goal {i}: ')}" for i in range(1, 6)]
        save_to_file(goals_list)
        return goals_list
    with open(FILENAME, "r") as f:
        return [line.strip() for line in f.readlines()]

def display_goals(goals):
    print("\n" + "⭐"*15)
    print("  🌟 WEEKLY GOAL TRACKER 🌟")
    print("⭐"*15)
    
    if not goals:
        print("    📭 (Your list is currently empty)")
        return

    completed_goals = sum(1 for goal in goals if "[X]" in goal)
    total_goals = len(goals)
    percentage = (completed_goals / total_goals) * 100 if total_goals > 0 else 0

    for idx, goal in enumerate(goals, 1):
        display_text = goal.replace("[ ]", "⬜").replace("[X]", "✅")
        print(f" {idx}. {display_text}")
    
    print("-" * 30)
    medal = "🥉" if percentage < 50 else "🥈" if percentage < 100 else "🥇"
    print(f" {medal} PROGRESS: {completed_goals}/{total_goals} ({percentage:.1f}%)")
    print("-" * 30)
    print(" 🔘 [Num] Toggle | 🗑️  [Num]d Delete | ➕ [A] Add | 🚪 [Q] Quit")

def main():
    goals = load_goals()
    
    while True:
        display_goals(goals)
        user_input = input("👉 Selection: ").strip().lower()
        
        if user_input == 'q':
            # Calculate final stats for the goodbye message
            total = len(goals)
            done = sum(1 for g in goals if "[X]" in g)
            
            print("\n" + "="*35)
            if total == 0:
                print("👋 See you later! Time to dream up some new goals! 💭✨")
            elif done == total:
                print("🎊 PERFECT SCORE! 🎊")
                print("🔥 You absolute legend! You crushed everything! 🏆💪🐐")
            elif done > 0:
                print("📈 Great work today!")
                print(f"🙌 You finished {done} tasks! Keep that momentum going! ⚡🚀")
            else:
                print("👋 Every big journey starts with one small step.")
                print("🌱 Tomorrow is a fresh chance to grow! You got this! 👊✨")
            print("="*35 + "\n")
            break
        
        elif user_input == 'a':
            new_task = get_non_empty_input("➕ Enter the new goal: ")
            goals.append(f"[ ] {new_task}")
            save_to_file(goals)
            print("✅ Goal added!")

        elif user_input.endswith('d'):
            try:
                num_str = user_input[:-1] 
                choice = int(num_str)
                if goal_exists(choice, goals):
                    removed = goals.pop(choice - 1)
                    save_to_file(goals)
                    print(f"🗑️  Successfully deleted: {removed}")
            except ValueError:
                print("⚠️  Invalid format. Use '3d'.")

        elif user_input.isdigit():
            choice = int(user_input)
            if goal_exists(choice, goals):
                idx = choice - 1
                if "[ ]" in goals[idx]:
                    goals[idx] = goals[idx].replace("[ ]", "[X]")
                    print("🎉 Awesome!")
                else:
                    goals[idx] = goals[idx].replace("[X]", "[ ]")
                save_to_file(goals)
        
        else:
            print("❓ Unknown command. Use a number, '3d', 'a', or 'q'.")

if __name__ == "__main__":
    main()