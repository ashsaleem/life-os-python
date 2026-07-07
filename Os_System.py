# """
# Project: Life OS
# Author: Ash Saleem
# Language: Python
# Description:
# A simple command-line application that allows users to manage personal goals by adding,
# viewing, and deleting them through an interactive menu.
#
# This project was built to practice Python fundamentals including loops, functions,
# lists, conditional statements, and problem solving.
# """

def show_menu():
    print("Menu:\n"
          "1. Add Goal\n"
          "2. View Goals\n"
          "3. Delete Goal\n"
          "4. Exit\n")
def add_goal(goals):
    print("You have choose Add Goal")
    goal=input("Enter your New goal:")
    goals.append(goal)
    print("Goal Added")
def view_goals(goals):
    if not goals:
        print("You have no goals")
    else:
        print("you have choose View Goals")
        for number, goal in enumerate(goals, start=1):
            print(f"{number}. {goal}")
def delete_goal(goals):
    print("you have choose Delete Goal")
    if not goals:
        print("You have no goals")
    else:
        goal = input("Enter the goal you want to delete")
        if goal in goals:
            goals.remove(goal)
            print("Goal deleted successfully")
        else:
            print("Invalid goal")
def main():
    print("Welcome to Life OS")
    goals=[]
    while True:
        show_menu()
        choice = int(input("Please enter your choice:"))
        if choice==1:
            add_goal(goals)
        elif choice==2:
            view_goals(goals)
        elif choice==3:
             delete_goal(goals)
        elif choice==4:
            print("Thanks for using Life OS! \n See you tomorrow.")
            break
        else:
            print("invalid choice")
main()
