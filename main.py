import tkinter as tk
from tkinter import simpledialog

root = tk.Tk()
root.title("ScoreBoard Player Calculator")
root.geometry("550x500")

label = tk.Label(root, text="Choose an option below", font=("Arial", 14))
label.pack(pady=20)

output = tk.Label(root, text="", font=("Arial", 11), justify="left", anchor="w", width=35, height=10, relief="groove")
output.pack(pady=15)


def on_click1():
    label.config(text="Open Player")

    file = open("playerstat.txt", "r")
    lines = file.readlines()
    file.close()

    name = simpledialog.askstring("Player", "Enter player's name:")

    if name == None:
        return

    for line in lines:
        data = line.strip().split(",")

        if data[0].lower() == name.lower():
            text = "Name: " + data[0]
            text = text + "\nPoints: " + data[1]
            text = text + "\nRebounds: " + data[2]
            text = text + "\nAssists: " + data[3]
            text = text + "\nBlocks: " + data[4]
            text = text + "\nSteals: " + data[5]
            text = text + "\nScore: " + data[6]
            output.config(text=text)
            return

    output.config(text="Player not found")


def on_click2():
    label.config(text="See Others Ratings")

    file = open("playerstat.txt", "r")
    lines = file.readlines()
    file.close()

    text = ""

    for line in lines:
        data = line.strip().split(",")
        text = text + data[0] + " - Score: " + data[6] + "\n"

    output.config(text=text)


def on_click3():
    label.config(text="Compare Results")

    file = open("playerstat.txt", "r")
    lines = file.readlines()
    file.close()

    name1 = simpledialog.askstring("Compare", "Enter first player's name:")
    name2 = simpledialog.askstring("Compare", "Enter second player's name:")

    if name1 == None or name2 == None:
        return

    text = ""

    for line in lines:
        data = line.strip().split(",")
        if data[0].lower() == name1.lower():
            text = text + data[0] + " Score: " + data[6] + "\n"

    for line in lines:
        data = line.strip().split(",")
        if data[0].lower() == name2.lower():
            text = text + data[0] + " Score: " + data[6]

    if text == "":
        output.config(text="Player not found")
    else:
        output.config(text=text)


def on_click5():
    label.config(text="Add Person")

    file = open("playerstat.txt", "a")

    again = "y"

    while again == "y":
        name = simpledialog.askstring("Add Player", "Enter player's name:")
        if name == None:
            break

        points = simpledialog.askfloat("Add Player", "Enter points per game:")
        if points == None:
            break

        rebounds = simpledialog.askfloat("Add Player", "Enter rebounds per game:")
        if rebounds == None:
            break

        assists = simpledialog.askfloat("Add Player", "Enter assists per game:")
        if assists == None:
            break

        blocks = simpledialog.askfloat("Add Player", "Enter blocks per game:")
        if blocks == None:
            break

        steals = simpledialog.askfloat("Add Player", "Enter steals per game:")
        if steals == None:
            break

        score = (points / 23 * 20) + (rebounds / 8 * 20) + (assists / 8 * 20) + (blocks / 3 * 20) + (steals / 3 * 20)

        line = name + "," + str(points) + "," + str(rebounds) + "," + str(assists) + "," + str(blocks) + "," + str(steals) + "," + str(round(score, 2))
        file.write(line + "\n")

        again = simpledialog.askstring("Again", "Add another player? y or n")
        if again == None:
            again = "n"

    file.close()
    output.config(text="Player saved")


button1 = tk.Button(root, text="Open Player", width=20, command=on_click1)
button1.pack(pady=4)

button2 = tk.Button(root, text="See Others Ratings", width=20, command=on_click2)
button2.pack(pady=4)

button3 = tk.Button(root, text="Compare Results", width=20, command=on_click3)
button3.pack(pady=4)

button5 = tk.Button(root, text="Add Person", width=20, command=on_click5)
button5.pack(pady=4)

root.mainloop()
