print("Welcome to AI Recommendation System")

choice = input("Enter your interest (Movies, Music, Books): ")

if choice.lower() == "movies":
    print("Recommended: Avengers, Rockstar, Yeh Jawaani Hai Deewani")

elif choice.lower() == "music":
    print("Recommended: Arijit Singh Songs,Jennie, Treasure")

elif choice.lower() == "books":
    print("Recommended: Harry Potter, The Alchemist, wings of fire")

else:
    print("Sorry, no recommendations available.")