from tkinter import*
sozluk={
    "one" : "bir",
    "two" : "iki",
    "three": "üç",
    "four" : "dört",
    "five" : "beş"
}
gui=Tk()
gui.title("Sözlük Programı")
gui.geometry("300x100")

deg1=StringVar()
deg1.set("İngilizce")

deg2=StringVar()
deg2.set("Türkçe")

def eslestirme(*args):
    secilen_ing=deg1.get()
    if secilen_ing in sozluk:
        deg2.set(sozluk[secilen_ing])
deg1.trace("w",eslestirme)

menu1= OptionMenu(gui,deg1,*sozluk.keys())
menu1.pack(side=LEFT, padx=10)

menu2=OptionMenu(gui,deg2,*sozluk.values())
menu2.pack(side=RIGHT, padx=10)

def cevir():
    print(deg1.get(), "-", deg2.get())
gui.mainloop()