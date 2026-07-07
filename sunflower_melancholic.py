
import tkinter as tk, math, random
W,H=1000,700
root=tk.Tk();root.title("Melancholic Sunflower")
c=tk.Canvas(root,width=W,height=H,highlightthickness=0);c.pack()
clouds=[[random.randint(-200,W),random.randint(40,180),random.uniform(.2,.5)] for _ in range(5)]
parts=[[random.random()*W,random.random()*H,random.uniform(-.2,.2),random.uniform(-.4,-.1)] for _ in range(60)]
t=0
ga=math.radians(137.507764)
def rgb(r,g,b):return f"#{r:02x}{g:02x}{b:02x}"
def frame():
    global t;t+=1;c.delete("all")
    # sky
    top=(35,55,100);bot=(255,170,110)
    for y in range(H):
        u=y/H
        c.create_line(0,y,W,y,fill=rgb(int(top[0]*(1-u)+bot[0]*u),int(top[1]*(1-u)+bot[1]*u),int(top[2]*(1-u)+bot[2]*u)))
    # sun glow
    sx,sy=170,150
    for r in range(90,20,-10):
        c.create_oval(sx-r,sy-r,sx+r,sy+r,fill="#FFD27A",outline="")
    # hills
    c.create_polygon(0,520,180,420,360,500,520,410,700,520,1000,430,1000,700,0,700,fill="#31463d",outline="")
    # clouds
    for cl in clouds:
        cl[0]+=cl[2]
        if cl[0]>W+120: cl[0]=-120
        x,y,_=cl
        for dx,dy,r in [(-40,0,28),(-10,-10,35),(30,-5,28),(0,10,36)]:
            c.create_oval(x+dx-r,y+dy-r,x+dx+r,y+dy+r,fill="#f3ece8",outline="")
    # grass
    for x in range(0,W,8):
        sway=math.sin(t*0.08+x*0.02)*6
        c.create_line(x,H,x+sway,H-45-random.randint(0,25),fill="#3e6d3d")
    # stem
    sway=math.sin(t*0.05)*18
    pts=[500,H-30,505,540,500+sway,410,500,290]
    c.create_line(*pts,smooth=True,width=10,fill="#557f46")
    # leaves
    for flip,y in [(-1,430),(1,490)]:
        px=500+sway
        c.create_polygon(px,y,px+flip*70,y-20,px+flip*90,y-60,px,y-55,fill="#5f9854",smooth=True,outline="#487744")
    # petals
    cx,cy=500,250
    for i in range(28):
        a=math.radians(i*360/28)+math.sin(t*0.03)*0.03
        r=72
        tipx=cx+math.cos(a)*(r+55); tipy=cy+math.sin(a)*(r+55)
        l=a-0.18; rr=a+0.18
        p=[cx+math.cos(l)*r,cy+math.sin(l)*r,tipx,tipy,cx+math.cos(rr)*r,cy+math.sin(rr)*r,cx+math.cos(a)*(r-8),cy+math.sin(a)*(r-8)]
        c.create_polygon(*p,fill="#F4C430",outline="#D59A00",smooth=True)
    c.create_oval(cx-70,cy-70,cx+70,cy+70,fill="#6b4320",outline="")
    for i in range(550):
        ang=i*ga;r=2.9*math.sqrt(i)
        if r<66:
            x=cx+math.cos(ang)*r;y=cy+math.sin(ang)*r
            c.create_oval(x-1.8,y-1.8,x+1.8,y+1.8,fill="#4a2d16",outline="")
    # particles
    for p in parts:
        p[0]+=p[2];p[1]+=p[3]
        if p[1]<0: p[0]=random.random()*W;p[1]=H
        c.create_oval(p[0]-2,p[1]-2,p[0]+2,p[1]+2,fill="#fff2b5",outline="")
    root.after(16,frame)
frame()
root.mainloop()
