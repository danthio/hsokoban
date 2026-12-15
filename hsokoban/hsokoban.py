import tkinter as tk
from PIL import Image,ImageTk,ImageDraw

import copy
import json
import os
import math

def bm_im(im):

	x,y=im.size

	im_=Image.new("RGBA",(x,y),(0,0,0,0))
	pixels=im_.load()

	for y_ in range(y):

		for x_ in range(x):


			col=im.getpixel((x_,y_))

			if col[-1]==255:


				pixels[x_,y_]=(*col[:3],180)

	return im_



boy=0
box=0
bomb=0
bomb2=0
wall=0
tree=0

home=0
back=0
quit=0

up_down=0

def load_im():
	global boy,box,bomb,bomb2,wall,tree
	global home,back,quit,up_down


	boy=Image.open("icons/boy.png")
	boy=boy.resize((50,50))
	boy=ImageTk.PhotoImage(boy)



	box=Image.open("icons/box.png")
	box=box.resize((50,50))
	box=ImageTk.PhotoImage(box)


	bomb=Image.open("icons/bomb.png")

	bomb2=bm_im(bomb)
	bomb=bomb.resize((50,50))
	bomb=ImageTk.PhotoImage(bomb)

	bomb2=bomb2.resize((50,50))
	bomb2=ImageTk.PhotoImage(bomb2)


	wall=Image.open("icons/wall.png")
	wall=wall.resize((50,50))
	wall=ImageTk.PhotoImage(wall)



	tree=Image.open("icons/tree.png")
	tree=tree.resize((50,50))
	tree=ImageTk.PhotoImage(tree)



	home=Image.open("icons/home.png")
	home=home.resize((25,25))
	home=ImageTk.PhotoImage(home)


	back=Image.open("icons/back.png")
	back=back.resize((25,25))
	back=ImageTk.PhotoImage(back)


	quit=Image.open("icons/quit.png")
	quit=quit.resize((25,25))
	quit=ImageTk.PhotoImage(quit)

	up_down=Image.open("icons/up_down.png")
	up_down=up_down.resize((30,30))
	up_down=ImageTk.PhotoImage(up_down)


level_1=[


["t","t","w","w","w","t","t","t","t"],
["t","t","w",0,"w","t","t","t","t"],
["t","t","w",0,"w","w","w","w","t"],
["w","w","w","b",0,"b",0,"w","t"],
["w","bm",0,"b","p","w","w","w","t"],
["w","w","w","w","b","w","t","t","t"],
["t","t","t","w",0,"w","t","t","t"],
["t","t","t","w","w","w","t","t","t"],
["t","t","t","t","t","t","t","t","t"],
[[3,1],[1,4],[4,6],[6,3]]
]



level_2=[


["w","w","w","w","w","t","t","t","t"],
["w",0,0,"p","w","t","t","t","t"],
["w",0,"b","b","w","t","w","w","w"],
["w",0,"b",0,"w","t","w",0,"w"],
["w","w","w",0,"w","w","w",0,"w"],
["t","w","w",0,0,0,0,0,"w"],
["t","w",0,0,0,"w",0,0,"w"],
["t","w",0,0,0,"w","w","w","w"],
["t","w","w","w","w","w","t","t","t"],
[[7,3],[7,4],[7,5]]

]



level_3=[

["t","w","w","w","w","t","t","t","t"],
["w","w",0,0,"w","t","t","t","t"],
["w",0,"p","b","w","t","t","t","t"],
["w","w","b",0,"w","w","t","t","t"],
["w","w",0,"b",0,"w","t","t","t"],
["w",0,"b",0,0,"w","t","t","t"],
["w",0,0,"b",0,"w","t","t","t"],
["w","w","w","w","w","w","t","t","t"],
["t","t","t","t","t","t","t","t","t"],
[[1,5],[1,6],[2,6],[3,6],[4,6]]


]


level_4=[

["t","w","w","w","w","t","t","t","t"],
["t","w","p",0,"w","w","w","t","t"],
["t","w",0,"b",0,0,"w","t","t"],
["w","w","w",0,"w",0,"w","w","t"],
["w",0,"w",0,"w",0,0,"w","t"],
["w",0,"b",0,0,"w",0,"w","t"],
["w",0,0,0,0,"b",0,"w","t"],
["w","w","w","w","w","w","w","w","t"],
["t","t","t","t","t","t","t","t","t"],
[[1,4],[1,5],[1,6]]

]


level_5=[

["t","t","w","w","w","w","w","w","t"],
["t","t","w",0,0,0,0,"w","t"],
["w","w","w","b","b","b",0,"w","t"],
["w","p",0,"b",0,0,0,"w","t"],
["w",0,"b",0,0,0,"w","w","t"],
["w","w","w","w",0,0,"w","t","t"],
["t","t","t","w","w","w","w","t","t"],
["t","t","t","t","t","t","t","t","t"],
["t","t","t","t","t","t","t","t","t"],
[[4,3],[5,3],[3,4],[4,4],[5,4]]

]


level_6=[
["t","t","w","w","w","w","w","t","t"],
["w","w","w",0,0,"p","w","t","t"],
["w",0,0,"b",0,0,"w","w","t"],
["w",0,0,0,"b",0,0,"w","t"],
["w","w","w",0,"b","b",0,"w","t"],
["t","t","w",0,0,0,"w","w","t"],
["t","t","w","w","w","w","w","t","t"],
["t","t","t","t","t","t","t","t","t"],
["t","t","t","t","t","t","t","t","t"],

[[4,2],[3,3],[5,3],[4,4]]

]



level_7=[
["t","t","w","w","w","w","t","t","t"],
["t","t","w",0,0,"w","t","t","t"],
["t","w","w",0,0,"w","w","t","t"],
["t","w",0,0,"b",0,"w","t","t"],
["w","w",0,"b",0,0,"w","w","t"],
["w",0,0,"w","b","b",0,"w","t"],
["w",0,0,"p",0,0,0,"w","t"],
["w","w","w","w","w","w","w","w","t"],
["t","t","t","t","t","t","t","t","t"],

[[3,1],[4,1],[4,2],[5,3]]

]


level_8=[
["w","w","w","w","w","w","w","w","t"],
["w",0,0,"w",0,0,0,"w","t"],
["w",0,"b",0,0,"b",0,"w","t"],
["w","p","b",0,"b",0,"w","w","t"],
["w",0,"b",0,0,"b",0,"w","t"],
["w",0,0,"w",0,0,0,"w","t"],
["w","w","w","w","w","w","w","w","t"],
["t","t","t","t","t","t","t","t","t"],
["t","t","t","t","t","t","t","t","t"],

[[3,2],[4,2],[3,3],[4,3],[3,4],[4,4]]

]



level_9=[
["w","w","w","w","w","w","t","t","t"],
["w",0,0,0,0,"w","t","t","t"],
["w",0,"b","b","b","w","w","t","t"],
["w",0,0,"w",0,0,"w","w","w"],
["w","w",0,0,0,0,"b",0,"w"],
["t","w",0,"p",0,0,0,0,"w"],
["t","w","w","w","w","w","w","w","w"],
["t","t","t","t","t","t","t","t","t"],
["t","t","t","t","t","t","t","t","t"],

[[4,3],[5,3],[4,4],[5,4]]

]


level_10=[
["w","w","w","w","w","w","w","t","t"],
["w",0,0,"b",0,0,"w","t","t"],
["w",0,0,"w",0,0,"w","t","t"],
["w",0,"b","b","b",0,"w","t","t"],
["w",0,0,"b",0,0,"w","t","t"],
["w",0,"b","b","b",0,"w","t","t"],
["w",0,0,"w","p",0,"w","t","t"],
["w","w","w","w","w","w","w","t","t"],
["t","t","t","t","t","t","t","t","t"],

[[1,1],[2,1],[4,1],[5,1],[1,2],[2,2],[4,2],[5,2]]

]


level_11=[
["t","w","w","w","w","w","t","t","t"],
["t","w",0,"p",0,"w","w","w","t"],
["w","w",0,"w","b",0,0,"w","t"],
["w",0,"b",0,0,0,0,"w","t"],
["w",0,0,"b","b",0,"w","w","t"],
["w","w","w",0,"w",0,"w","t","t"],
["t","t","w",0,"w",0,"w","t","t"],
["t","t","w","w","w","w","w","t","t"],
["t","t","t","t","t","t","t","t","t"],

[[2,3],[3,3],[5,3],[5,5]]

]



level_12=[
["w","w","w","w","w","w","t","t","t"],
["w",0,0,0,0,"w","t","t","t","t"],
["w",0,"b",0,"p","w","t","t","t"],
["w","w","b",0,0,"w","t","t","t"],
["w",0,"b",0,"w","w","t","t","t"],
["w",0,"b",0,"w","t","t","t","t"],
["w",0,"b",0,"w","t","t","t","t"],
["w",0,0,0,"w","t","t","t","t"],
["w","w","w","w","w","t","t","t","t"],

[[2,3],[2,4],[2,5],[2,6],[2,7]]

]



level_13=[
["t","t","w","w","w","w","t","t","t"],
["t","t","w",0,0,"w","t","t","t"],
["w","w","w","b",0,"w","w","t","t"],
["w",0,0,"b",0,"p","w","t","t"],
["w",0,0,"b",0,0,"w","t","t"],
["w",0,0,"b",0,"w","w","t","t"],
["w",0,0,"b",0,"w","t","t","t"],
["t","t","w",0,"w","w","t","t","t"],
["t","t","w","w","w","t","t","t","t"],

[[3,3],[3,4],[3,5],[3,6],[3,7]]

]



level_14=[
["w","w","w","w","w","t","t","t","t"],
["w",0,0,0,"w","w","w","w","w"],
["w",0,"w",0,"w",0,0,0,"w"],
["w",0,"b",0,0,0,"b",0,"w"],
["w",0,0,"w","b","w","b","w","w"],
["w",0,"p","b",0,0,0,"w","t"],
["w",0,0,0,0,"w","w","w","t"],
["w","w","w","w","w","w","t","t","t"],
["t","t","t","t","t","t","t","t","t"],

[[1,4],[2,4],[1,5],[1,6],[2,6]]

]



level_15=[
["t","w","w","w","w","w","w","t","t"],
["t","w",0,0,0,0,"w","w","t"],
["w","w",0,"w","w","b",0,"w","t"],
["w",0,0,0,"b",0,0,"w","t"],
["w",0,0,"w","b",0,0,"w","t"],
["w",0,0,"p",0,"w","w","w","t"],
["w","w","w","w","w","w","t","t","t"],
["t","t","t","t","t","t","t","t","t"],
["t","t","t","t","t","t","t","t","t"],

[[2,2],[2,3],[3,3]]

]

levels={
1:[level_1],
2:[level_2],
3:[level_3],
4:[level_4],
5:[level_5],
6:[level_6],
7:[level_7],
8:[level_8],
9:[level_9],
10:[level_10],
11:[level_11],
12:[level_12],
13:[level_13],
14:[level_14],
15:[level_15],
}


level=1






def main():
	global can
	global level,levels
	global boy,box,bomb,bomb2,wall,tree
	global home,back,quit


	ar=levels[level][-1]

	#print(ar)


	can.delete("all")

	can.create_image(2.5,2.5,image=home,anchor="nw")
	can.create_image(int(can["width"])-2.5-25,2.5, image=quit,anchor="nw")
	can.create_image(int(can["width"])-2.5-25-10-25,2.5, image=back,anchor="nw")	


	can.create_text(int(can["width"])/2,15,text=f"Level - {level}",font=("FreeMono",13),fill="#ffffff")


	y_=30
	for y in range(9):


		x_=0

		for x in range(9):

			if ar[y][x]=="t":

				can.create_image(x_,y_,image=tree,anchor="nw")


			elif ar[y][x]=="w":

				can.create_image(x_,y_,image=wall,anchor="nw")


			else:

				can.create_rectangle(x_,y_, x_+50,y_+50,fill="#00ff00",outline="#00ff00")

				con=0

				if ar[y][x]=="b":

					con=1

					can.create_image(x_,y_,image=box,anchor="nw")

					
				elif ar[y][x]=="p":
					con=1

					can.create_image(x_,y_,image=boy,anchor="nw")



				for p in ar[-1]:

					_x,_y=p



					if p==[x,y]:

						if con==0:

							can.create_image(x_,y_,image=bomb,anchor="nw")
						else:
							can.create_image(x_,y_,image=bomb2,anchor="nw")


						break




			x_+=50



		y_+=50




def draw_rounded_rect(x1,y1,x2,y2,r,fill,outline="#000000",width=1):


	w_=abs(x2-x1)
	h_=abs(y2-y1)



	_w=int(round(w_*4,0))
	_h=int(round(_w*h_/w_,0))

	r_=r*4


	ar=[]


	cx,cy=r_,r_

	a_=180


	for a in range(90):

		x=r_*math.sin(math.radians(a_))+cx
		y=r_*math.cos(math.radians(a_))+cy


		x=int(round(x,0))
		y=int(round(y,0))


		ar.append((x,y))

		a_+=1

	cx,cy=r_,_h-r_

	a_=270


	for a in range(90):

		x=r_*math.sin(math.radians(a_))+cx
		y=r_*math.cos(math.radians(a_))+cy


		x=int(round(x,0))
		y=int(round(y,0))


		ar.append((x,y))

		a_+=1



	cx,cy=_w-r_,_h-r_

	a_=0


	for a in range(90):

		x=r_*math.sin(math.radians(a_))+cx
		y=r_*math.cos(math.radians(a_))+cy


		x=int(round(x,0))
		y=int(round(y,0))


		ar.append((x,y))

		a_+=1



	cx,cy=_w-r_,r_

	a_=90


	for a in range(90):

		x=r_*math.sin(math.radians(a_))+cx
		y=r_*math.cos(math.radians(a_))+cy


		x=int(round(x,0))
		y=int(round(y,0))


		ar.append((x,y))

		a_+=1



	im=Image.new("RGBA",(_w,_h),(0,0,0,0))


	draw=ImageDraw.Draw(im)

	draw.polygon(ar,fill=fill,outline=outline,width=width*4)


	im=im.resize((int(round(w_,0)),int(round(h_,0))))

	#im.show()

	return im









w,h=int(50*9),int(50*9)+30
root=tk.Tk()

wd=root.winfo_screenwidth()
ht=root.winfo_screenheight()

root.geometry(f"{w}x{h}+{int((wd-w)/2)}+{int((ht-h)/2)}")
root.resizable(0,0)


can=tk.Canvas(width=w,height=h,bg="#000000",relief="flat",highlightthickness=0,border=0)
can.place(in_=root,x=0,y=0)

def get_p():
	global levels,level

	y_=0


	for y in range(9):

		x_=0

		for x in range(9):


			if levels[level][-1][y][x]=="p":


				return [x_,y_]


			x_+=1

		y_+=1



def get_item(y,x):

	global levels,level


	return levels[level][-1][y][x]



def up(e):

	global levels,level
	global game


	p=get_p()



	x,y=p


	x_=x

	y_=y-1

	item=get_item(y_,x_)


	ar = copy.deepcopy(levels[level][-1])


	if item==0:

		

		ar[y][x]=0

		ar[y_][x_]="p"


		levels[level].append(copy.deepcopy(ar))






		


		main()

	elif item=="b":
		
		if ar[y_-1][x_]=="b" or ar[y_-1][x_]=="w":

			return


		ar[y][x]=0


		ar[y_-1][x_]="b"
		ar[y_][x_]="p"


		levels[level].append(copy.deepcopy(ar))


		

		main()





def down(e):

	global levels,level
	global game


	p=get_p()



	x,y=p


	x_=x

	y_=y+1

	item=get_item(y_,x_)


	ar = copy.deepcopy(levels[level][-1])



	if item==0:

		ar[y][x]=0

		ar[y_][x_]="p"


		levels[level].append(copy.deepcopy(ar))



		


		main()

	elif item=="b":

		if ar[y_+1][x_]=="b" or ar[y_+1][x_]=="w":
			return

		ar[y][x]=0


		ar[y_+1][x_]="b"
		ar[y_][x_]="p"

		levels[level].append(copy.deepcopy(ar))
		

		main()





def right(e):

	global levels,level
	global game


	p=get_p()



	x,y=p


	x_=x+1

	y_=y

	item=get_item(y_,x_)


	ar = copy.deepcopy(levels[level][-1])


	if item==0:

		ar[y][x]=0

		ar[y_][x_]="p"


		levels[level].append(copy.deepcopy(ar))


		


		main()

	elif item=="b":

		if ar[y_][x_+1]=="b" or ar[y_][x_+1]=="w":
			return


		ar[y][x]=0


		ar[y_][x_+1]="b"
		ar[y_][x_]="p"

		levels[level].append(copy.deepcopy(ar))
		

		main()


def left(e):

	global levels,level
	global game


	p=get_p()



	x,y=p


	x_=x-1

	y_=y

	item=get_item(y_,x_)


	ar = copy.deepcopy(levels[level][-1])





	if item==0:

		ar[y][x]=0

		ar[y_][x_]="p"

		

		levels[level].append(copy.deepcopy(ar))



		main()

	elif item=="b":

		if ar[y_][x_-1]=="b" or ar[y_][x_-1]=="w":
			return

	
		ar[y][x]=0


		ar[y_][x_-1]="b"
		ar[y_][x_]="p"

		

		levels[level].append(copy.deepcopy(ar))



		main()






def b1(e):


	global can
	global game
	global levels,level

	global st
	global intro_obj
	global sel_lv,sel_lv_txt


	if st=="intro":

		for i in intro_obj:

			con=0


			x1,y1,x2,y2=intro_obj[i]["coords"]


			cx,cy=x1+15,y1+15

			r=math.sqrt((e.x-cx)**2+(e.y-cy)**2)

			if r<=15:
				con=1


			if con==0:
				cx,cy=x2-15,y1+15

				r=math.sqrt((e.x-cx)**2+(e.y-cy)**2)

				if r<=15:
					con=1


			if con==0:

				if x1+15<=e.x<=x2-15:

					if y1<=e.y<=y2:
						con=1


			if con==1:

				if i=="Continue":
					pass

				elif i=="New Game":


					level=1

					main()

					st="game"

					return

				elif i=="Select Level":

					select_level()

					return

	elif st=="sel_lv":



		#home

		if 2.5<=e.x<=2.5+25:
			if 2.5<=e.y<=2.5+25:

				intro()


		x1,y1,x2,y2=sel_lv["up_down"][0]


		if x1<=e.x<=x2:
			if y1<=e.y<=y2:

				if not sel_lv["val"]+1>15:

					sel_lv["val"]+=1

					can.itemconfig(sel_lv_txt,text=f"Level - {sel_lv["val"]}")

					return



		x1,y1,x2,y2=sel_lv["up_down"][1]


		if x1<=e.x<=x2:
			if y1<=e.y<=y2:

				if not sel_lv["val"]-1<1:

					sel_lv["val"]-=1

					can.itemconfig(sel_lv_txt,text=f"Level - {sel_lv["val"]}")

					return


		x1,y1,x2,y2=sel_lv["sel_play"]["coords"]

		con=0

		cx,cy=x1+15,y1+15

		r=math.sqrt((e.x-cx)**2+(e.y-cy)**2)

		if r<=15:
			con=1


		if con==0:
			cx,cy=x2-15,y1+15

			r=math.sqrt((e.x-cx)**2+(e.y-cy)**2)

			if r<=15:
				con=1


		if con==0:

			if x1+15<=e.x<=x2-15:

				if y1<=e.y<=y2:
					con=1


		if con==1:


			level=sel_lv["val"]

			main()

			st="game"

			return
			


	elif st=="game":

		#home

		if 2.5<=e.x<=2.5+25:
			if 2.5<=e.y<=2.5+25:

				intro()


		#back

		if int(can["width"])-2.5-25-10-25<=e.x<=int(can["width"])-2.5-25-10-25+25:
			if 2.5<=e.y<=2.5+25:



				if len(levels[level])>1:


					levels[level].pop()

					main()






				return




		#quit

		if int(can["width"])-2.5-25<=e.x<=int(can["width"])-2.5-25+25:
			if 2.5<=e.y<=2.5+25:

				pass




can.bind("<Button-1>",b1)

can.bind("<Up>",up)
can.bind("<Down>",down)
can.bind("<Right>",right)
can.bind("<Left>",left)



load_im()

st=None

intro_obj={}
def intro():
	global st
	global intro_obj

	st="intro"


	intro_obj={}


	ar=[]

	dir_=os.listdir("data")

	try:

		v=dir_.index("save.json")

		ar.append("Continue")

	except:

		pass


	ar.append("New Game")
	ar.append("Select Level")


	can.delete("all")
	can["bg"]="#000000"


	y=(int(can["height"])-(30*len(ar)+(20*len(ar)-1)))/2

	sz=200


	for i in ar:

		intro_obj[i]={"coords":[int(can["width"])/2-sz/2,y, int(can["width"])/2+sz/2,y+30],"image":None}

		x1,y1,x2,y2=intro_obj[i]["coords"]


		im=draw_rounded_rect(x1,y1,x2,y2,15,"#ffffff",outline="#ffffff",width=1)




		intro_obj[i]["image"]=ImageTk.PhotoImage(im)

		can.create_image(x1,y1,image=intro_obj[i]["image"],anchor="nw")

		can.create_text(x1+(x2-x1)/2,y1+15,text=i,font=("FreeMono",13),fill="#000000")

		y+=30+20















sel_lv={}

sel_lv_txt=""
def select_level():

	global sel_lv
	global up_down
	global st
	global sel_lv_txt
	global home

	can.delete("all")


	can.create_image(2.5,2.5,image=home,anchor="nw")




	st="sel_lv"

	sel_lv={}

	sz=200

	y=int(can["height"])/2-15

	sel_lv["sel"]={"coords":[int(can["width"])/2-sz/2,y, int(can["width"])/2+sz/2,y+30],"image":None}


	x1,y1,x2,y2=sel_lv["sel"]["coords"]


	im=draw_rounded_rect(x1,y1,x2,y2,15,"#000000",outline="#ffffff",width=1)

	sel_lv["sel"]["image"]=ImageTk.PhotoImage(im)

	can.create_image(x1,y1,image=sel_lv["sel"]["image"],anchor="nw")


	sel_lv["val"]=1

	sel_lv_txt=can.create_text(x1+(x2-x1)/2,y1+15,text=f"Level - {sel_lv["val"]}",font=("FreeMono",13),fill="#ffffff")

	sel_lv["up_down"]=[[x2-15-30,y1, x2-15,y1+15],[x2-15-30,y1+15, x2-15,y2]]

	can.create_image(x2-15-30,y1,image=up_down,anchor="nw")

	


	y=int(can["height"])-20-30

	sel_lv["sel_play"]={"coords":[int(can["width"])/2-sz/2,y, int(can["width"])/2+sz/2,y+30],"image":None}


	x1,y1,x2,y2=sel_lv["sel_play"]["coords"]

	im=draw_rounded_rect(x1,y1,x2,y2,15,"#ff0000",outline="#ff0000",width=1)

	sel_lv["sel_play"]["image"]=ImageTk.PhotoImage(im)

	can.create_image(x1,y1,image=sel_lv["sel_play"]["image"],anchor="nw")

	can.create_text(x1+(x2-x1)/2,y1+15,text="Play",font=("FreeMono",13),fill="#ffffff")





os.makedirs("data",exist_ok=True)


intro()

can.focus_set()

root.mainloop()