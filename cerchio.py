import g2d

while True:
    r = int(input("Inserisci un valore tra 0 e 200: \n"))
    if r > 0 and r < 200:
        break
    else:
        print("Errore, valore sbagliato")

g2d.init_canvas((800,800))
g2d.set_color((255,0,0))
g2d.draw_circle((400,400), r)

g2d.draw_text(f"Area: {3.14*r**2}", (400,400+r+50), 50)
g2d.draw_text(f"Circonferenza: {2*3.14*r}", (400,400-r-50), 50)

g2d.main_loop()