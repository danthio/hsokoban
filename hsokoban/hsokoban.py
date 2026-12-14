import tkinter as tk
from PIL import Image,ImageTk,ImageDraw


boy=0
box=0
bomb=0
bomb2=0
wall=0
tree=0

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





def load_im():
	global boy,box,bomb,bomb2,wall,tree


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

levels={
1:level_1,
2:level_2,
3:level_3,
4:level_4,
5:level_5,
}


level=4







def main():
	global can
	global level,levels
	global boy,box,bomb,bomb2,wall,tree


	ar=levels[level]

	#print(ar)


	can.delete("all")


	y_=0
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


w,h=int(50*9),int(50*9)
root=tk.Tk()

wd=root.winfo_screenwidth()
ht=root.winfo_screenheight()

root.geometry(f"{w}x{h}+{int((wd-w)/2)}+{int((ht-h)/2)}")



can=tk.Canvas(width=w,height=h,bg="#000000",relief="flat",highlightthickness=0,border=0)
can.place(in_=root,x=0,y=0)

def get_p():
	global levels,level

	y_=0


	for y in range(9):

		x_=0

		for x in range(9):


			if levels[level][y][x]=="p":


				return [x_,y_]


			x_+=1

		y_+=1



def get_item(y,x):

	global levels,level


	return levels[level][y][x]



def up(e):

	global levels,level


	p=get_p()



	x,y=p


	x_=x

	y_=y-1

	item=get_item(y_,x_)



	if item==0:

		levels[level][y][x]=0

		levels[level][y_][x_]="p"


		main()

	elif item=="b":
		
		if levels[level][y_-1][x_]=="b" or levels[level][y_-1][x_]=="w":

			return


		levels[level][y][x]=0


		levels[level][y_-1][x_]="b"
		levels[level][y_][x_]="p"

		main()





def down(e):

	global levels,level


	p=get_p()



	x,y=p


	x_=x

	y_=y+1

	item=get_item(y_,x_)



	if item==0:

		levels[level][y][x]=0

		levels[level][y_][x_]="p"


		main()

	elif item=="b":

		if levels[level][y_+1][x_]=="b" or levels[level][y_+1][x_]=="w":
			return

		levels[level][y][x]=0


		levels[level][y_+1][x_]="b"
		levels[level][y_][x_]="p"

		main()





def right(e):

	global levels,level


	p=get_p()



	x,y=p


	x_=x+1

	y_=y

	item=get_item(y_,x_)



	if item==0:

		levels[level][y][x]=0

		levels[level][y_][x_]="p"


		main()

	elif item=="b":

		if levels[level][y_][x_+1]=="b" or levels[level][y_][x_+1]=="w":
			return


		levels[level][y][x]=0


		levels[level][y_][x_+1]="b"
		levels[level][y_][x_]="p"

		main()


def left(e):

	global levels,level


	p=get_p()



	x,y=p


	x_=x-1

	y_=y

	item=get_item(y_,x_)



	if item==0:

		levels[level][y][x]=0

		levels[level][y_][x_]="p"


		main()

	elif item=="b":

		if levels[level][y_][x_-1]=="b" or levels[level][y_][x_-1]=="w":
			return

	
		levels[level][y][x]=0


		levels[level][y_][x_-1]="b"
		levels[level][y_][x_]="p"


		main()










can.bind("<Up>",up)
can.bind("<Down>",down)
can.bind("<Right>",right)
can.bind("<Left>",left)



load_im()

main()


can.focus_set()

root.mainloop()