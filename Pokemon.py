import requests
import json
import tkinter

def get_pokemon():
    name_pokemon = entry1.get().lower()
    url = f"https://pokeapi.co/api/v2/pokemon/{name_pokemon}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        #print(json.dumps(data, indent=4))
        text1.delete("1.0", tkinter.END)
        text1.insert("1.0",f"id:{data['id'],data['cries']}")
    else:
        text1.delete("1.0", tkinter.END)
        text1.insert("1.0","Your Pokemon not found")

window = tkinter.Tk()
window.title("Pokemon")
window.minsize(400, 400)


lable1 = tkinter.Label(text="What is your Pokemon name:")
lable1.config(font=("Arial", 20, "bold"))
lable1.pack(pady=10)

entry1 = tkinter.Entry(window)
entry1.pack()

lable2 = tkinter.Label(text="The resault:")
lable2.config(font=("Arial", 20, "bold"))
lable2.pack(pady=10)

text1 = tkinter.Text(window)
text1.config(height=20, width=40)
text1.pack()


button1 = tkinter.Button(window, text="Get Pokemon", command=get_pokemon)
button1.pack()


window.mainloop()