import random

# Changed "papers" to "paper" to match the conditions below
options = ["rock", "paper", "scissors"]

# Dictionary to easily add visual anchors (emojis) to choices
emojis = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}

print("Welcome to Rock, Paper, Scissors! 🎮")

while True: 
    # 1. Bot makes a new choice EVERY round
    bot_choice = random.choice(options)
    
    # 2. Get user input
    user_choice = input("\nChoose rock, paper, or scissors (or 'q' to quit): ").lower().strip()
    
    # 3. Check for exit condition
    if user_choice == 'q': 
        print("👋 Thanks for playing! See you next time!")
        break 
        
    # 4. Check for invalid inputs
    if user_choice not in options:
        print("⚠️ Invalid choice! Please type 'rock', 'paper', or 'scissors'.")
        continue

    # Get emojis for display
    u_emoji = emojis[user_choice]
    b_emoji = emojis[bot_choice]

    print(f"You: {u_emoji} {user_choice.capitalize()} vs Bot: {b_emoji} {bot_choice.capitalize()}")

    # 5. Game Logic
    if user_choice == bot_choice: 
        print(f"🤝 It's a tie! Both chose {user_choice}.")
        # No break here, so you can play again!
        
    elif (user_choice == "rock" and bot_choice == "scissors") or \
         (user_choice == "paper" and bot_choice == "rock") or \
         (user_choice == "scissors" and bot_choice == "paper"):
        print(f"🎉 You win! {user_choice.capitalize()} beats {bot_choice.capitalize()}.")
        
    else:
        print(f"❌ You lose! {bot_choice.capitalize()} beats {user_choice.capitalize()}.")
