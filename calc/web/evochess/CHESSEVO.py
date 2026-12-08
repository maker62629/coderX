# Evo Chess by gcmvanloon, MIT licence: github.com/gcmvanloon/ti84evoChess
A4=str;p=len;k=abs;K=range;import ti_draw as M,ti_system as B8,random,gc;B=M.set_color;D=M.draw_text;M.set_pen('thin','solid');Z=3;AE=0
def v(px,py,xs,ys,fill,outline):A=py+-18;xs=[px+A for A in xs];ys=[A+B for B in ys];B(fill[0],fill[1],fill[2]);M.fill_poly(xs,ys);B(outline[0],outline[1],outline[2]);M.draw_poly(xs,ys)
def B9(px,py,fill,outline,checked):
	if checked:fill=220,0,0
	xs=7,9,9,11,11,9,9,14,15,14,11,13,14,2,3,5,2,1,2,7,7,5,5,7,7;ys=0,0,2,2,4,4,5,5,6,8,12,14,15,15,14,12,8,6,5,5,4,4,2,2,0;v(px,py,xs,ys,fill,outline)
def AZ(p,px,py,white_piece,checked=False):
	A=p.lower();fill=(255,255,255)if white_piece else(0,0,0);outline=(0,0,0)if white_piece else(255,255,255)
	if A=='p':E=7,9,11,11,10,9,9,11,13,14,1,2,4,6,6,5,4,4,6,7;F=0,0,2,4,5,6,8,11,13,15,15,13,11,8,6,5,4,2,0,0;v(px,py,E,F,fill,outline)
	elif A=='r':G=1,4,4,6,6,10,10,12,12,15,15,13,12,12,14,15,1,2,4,4,3,1,1;H=1,1,4,4,1,1,4,4,1,1,6,6,8,11,13,15,15,13,11,8,6,6,1;v(px,py,G,H,fill,outline)
	elif A=='n':I=6,6,1,3,9,9,6,5,14,13,12,10,6;J=0,2,6,9,8,9,10,15,15,9,4,1,0;v(px,py,I,J,fill,outline)
	elif A=='b':C=py+-18;K=8,6,5,4,3,3,4,5,7,9,11,12,13,13,12,11,10,9,8;L=4,4,5,6,8,9,10,11,12,12,11,10,9,7,6,5,4,4,4;N=2,14,14,2,2;O=13,13,15,15,13;B(fill[0],fill[1],fill[2]);M.fill_circle(px+8,C+2,2);B(outline[0],outline[1],outline[2]);M.draw_circle(px+8,C+2,2);v(px,py,K,L,fill,outline);M.draw_line(px+10,C+5,px+7,C+9);M.draw_line(px+11,C+5,px+8,C+9);v(px,py,N,O,fill,outline)
	elif A=='q':D=py+-18;P=2,3,5,6,8,10,11,13,14,15,14,11,13,14,2,3,5,2,1,2;Q=5,5,4,3,5,3,4,5,5,6,8,12,14,15,15,14,12,8,6,5;B(fill[0],fill[1],fill[2]);M.fill_circle(px+8,D+1,1);B(outline[0],outline[1],outline[2]);M.draw_circle(px+8,D+1,1);v(px,py,P,Q,fill,outline)
	elif A=='k':B9(px,py,fill,outline,checked)
E=4;F=6;A5=4,6;A6=4,1;H=[];Aq=[None]*16;I=J=None;b=-1;C=W=0;Q=R=l=0;e=1;AF=False;L='SELECT PIECE';O='';c=w=False;G=-1;x=False;y=z=A0=-1;q=0;AG=AH=a=0;A7={'p':0,'n':0,'b':0,'r':0,'q':0};A8={'p':0,'n':0,'b':0,'r':0,'q':0};f=g=h=i=True;S=U=-1
def m(p):return p in'prnbqk'
def n(p):return p in'PRNBQK'
def AP(a,b):return m(a)and m(b)or n(a)and n(b)
def Aa():
	try:return int(B8.get_key(0))
	except:return 0
def Ab():
	while Aa()!=0:0
	while True:
		A=Aa()
		if A!=0:
			while Aa()!=0:0
			return A
def X(x,y,w,h):M.fill_rect(x,y+-18,w,h)
def AQ(x,y,w,h):M.draw_rect(x,y+-18,w,h)
def Ac(x,y):
	if(x+y)%2==0:return 205,185,145
	return 120,80,45
def Ar(x,y):
	if(x+y)%2==0:return 170,200,135
	return 80,115,60
def As(x,y):
	p=A[y][x]
	if p=='.':return
	px=115+x*18+1;py=26+y*18+1;checked=p=='k'and G==0 or p=='K'and G==1;AZ(p,px,py,m(p),checked)
def V(x,y,color):B(color[0],color[1],color[2]);AQ(115+x*18,26+y*18,17,17)
def T(x,y):
	A=Ac(x,y);V(x,y,A)
	if x==E and y==F:V(x,y,(255,220,0))
	elif J is not None and x==J[0]and y==J[1]:V(x,y,(0,200,255))
	elif I is not None and(x==I[0]and y==I[1]or x==I[2]and y==I[3]):V(x,y,Ar(x,y))
def P(x,y):
	A=Ac(x,y)
	if I is not None and(x==I[0]and y==I[1]or x==I[2]and y==I[3]):A=Ar(x,y)
	C=115+x*18;D=26+y*18;B(A[0],A[1],A[2]);X(C,D,17,17);As(x,y)
def N():
	B(232,236,244);X(0,45,100,108)
	if w:B(0,0,0);D(5,53,'RETURN?');M.draw_line(5,58,95,58);AK(0,'YES',False,2);AK(1,'NO',True,2);return
	if b>=0:B(0,0,0);D(5,53,'REPLAY');D(5,77,A4(b)+'/'+A4(p(H)));D(5,101,'ARROWS');return
	if O!=''or c:
		B(0,0,0);D(5,53,'GO AGAIN');M.draw_line(5,58,95,58);choices=At()
		for A in K(p(choices)):AK(A,choices[A],A==0,p(choices))
		N=O+' WINS'if O!=''else'STALEMATE';E=A9(N)+16;F=38;I=115+(144-E)//2;J=26+(144-F)//2;B(245,245,245);X(I,J,E,F);B(255,220,0);AQ(I,J,E-1,F-1);AQ(I+1,J+1,E-3,F-3);B(0,0,0);D(I+(E-A9(N))//2,J+11,N);return
	if x:
		B(0,0,0);D(5,53,'PROMOTE');M.draw_line(5,58,95,58);A=0
		while A<4:Ax(A,'qrbn'[A],A==q,4);A+=1
		B(0,0,0);D(5,111,'ENTER');return
	if AF:
		if e==0:B(0,0,180);D(5,53,'WHITE')
		else:B(180,0,0);D(5,53,'BLACK')
		B(0,0,0);D(5,69,'THINKING');return
	if C==0:B(0,0,180);D(5,53,'WHITE')
	else:B(180,0,0);D(5,53,'BLACK')
	B(0,0,0);D(5,69,'TO MOVE')
	if G==C:B(220,0,0);D(5,85,'CHECK')
	B(0,0,0)
	if H is None and L=='SELECT PIECE':D(5,103,'HISTORY');D(5,119,'FULL');return
	if L=='SELECT PIECE':D(5,103,'SELECT');D(5,119,'PIECE')
	elif L=='SELECT TARGET':D(5,103,'SELECT');D(5,119,'TARGET')
	elif L=='ILLEGAL MOVE':D(5,103,'ILLEGAL');D(5,119,'MOVE')
	else:D(5,103,L)
def At():
	if H:return'AGAIN','REPLAY','MENU'
	return'YES','NO'
def BA():
	A=AG-AH
	if A>0:return'W+'+A4(A)
	if A<0:return'B+'+A4(-A)
	return'+0'
def A9(text):return p(text)*10-2
def AI():
	B(232,236,244);X(115,187,49,19);text=BA()
	if text=='+0':B(0,0,0)
	elif text[0]=='W':B(0,0,180)
	else:B(180,0,0)
	D(115,190,text)
def AA():text='MOVES '+A4(a);A=257;B(232,236,244);X(165,187,95,19);B(0,0,0);D(A-A9(text),190,text)
def Ad(x,captures,white_piece):
	C=['q','r','b','n','p'];A=0
	for piece in C:
		count=captures[piece]
		if count>0:py=48+A*18;AZ(piece,x,py,white_piece);B(0,0,0);D(x+16,py+1,A4(count));A+=1
def AR(side=-1):
	B(232,236,244)
	if side<0:X(260,26,59,120);B(0,0,180);D(263,26,'W');B(180,0,0);D(294,26,'B');Ad(260,A7,False);Ad(290,A8,True)
	else:x=260+side*30;X(x,48,29,98);Ad(x,A7 if side==0 else A8,side==1)
def AS():
	global AG,AH;AG=AH=0
	for D in A:
		for piece in D:
			B=piece.lower()
			if B in{'p':1,'n':3,'b':3,'r':5,'q':9,'k':0}:
				C={'p':1,'n':3,'b':3,'r':5,'q':9,'k':0}[B]
				if m(piece):AG+=C
				else:AH+=C
def BB(captured_piece,side):
	B=captured_piece.lower()
	if B=='k':return'.'
	captures=A7 if side==0 else A8;C=1 if B=='q'else 8 if B=='p'else 2;count=0
	for D in A:
		for piece in D:
			if piece==captured_piece:count+=1
	if count+captures[B]>=C:B='p'
	captures[B]+=1;return B
def AJ():
	global A5,A6
	if C==0:A5=E,F
	else:A6=E,F
def Au():global E,F;A=E;B=F;E,F=A5 if C==0 else A6;T(A,B);V(E,F,(255,220,0))
def Ae():
	global I;E=I;I=None
	if E is not None:
		A,B,C,D=E;P(A,B);T(A,B)
		if C!=A or D!=B:P(C,D);T(C,D)
def Av(x,y,w,h,selected):
	if selected:B(255,210,90)
	else:B(232,236,244)
	X(x,y,w+1,h+1)
def Aw(x,y,w,text,selected):Av(x,y,w,24,selected);B(0,0,0);D(x+(w-A9(text))//2,y+4,text)
def Ax(index,piece,selected,count):
	x=4+index*22;y=82;Av(x,y,20,20,selected)
	if A0==1:piece=piece.upper()
	AZ(piece,x+2,y+2,A0==0)
def AK(index,text,selected,count):Aw(5,79+index*24 if count==3 else 83+index*28,90,text,selected)
def Ay(index,text,selected,count):y=96 if count==2 else 82;Aw(70,y+index*30,180,text,selected)
def Af(title,choices,selected,back_text):
	M.clear();B(232,236,244);X(0,18,320,210);B(0,0,0);D((320-A9('CHESS'))//2,28,'CHESS');D((320-A9(title))//2,52,title);M.draw_line(70,58,250,58);A=0
	while A<p(choices):Ay(A,choices[A],A==selected,p(choices));A+=1
	B(0,0,0);D(48,178,'ARROWS: MOVE');D(48,196,'ENTER: OK');D(202,196,'CLEAR: '+back_text)
def r():
	if Q==0:Af('NUMBER OF PLAYERS',('1 PLAYER','2 PLAYERS'),R,'QUIT')
	elif Q==1:Af('PLAY AS',('WHITE','BLACK'),R,'BACK')
	else:Af('DIFFICULTY',('EASY','MEDIUM','HARD'),R,'BACK')
def AT(selected,choices,draw_option):
	count=p(choices)
	while True:
		A=Ab();B=selected
		if A==25 or A==24:
			selected-=1
			if selected<0:selected=count-1
		elif A==34 or A==26:
			selected+=1
			if selected==count:selected=0
		elif A==105:return selected
		elif A==45:return 45
		if selected!=B:draw_option(B,choices[B],False,count);draw_option(selected,choices[selected],True,count)
def BC():
	global Z,AE
	if R==0:Z=1;AE=150
	elif R==1:Z=2;AE=40
	else:Z=3;AE=0
def AB():global A,E,F;global A5,A6,I;global H;global b;global J,C,L;global O,c,w,G;global x,y,z;global A0,q;global AG,AH,a;global f,g;global h,i;global S,U;global A7,A8;global AF;global l,e;A=list(map(list,('RNBQKBNR','PPPPPPPP','........','........','........','........','pppppppp','rnbqkbnr')));A5=4,6;A6=4,1;E,F=A6 if W==1 and l==1 else A5;I=J=None;H=[];b=-1;C=0;L='SELECT PIECE';O='';c=w=False;G=-1;AF=False;x=False;y=z=A0=-1;q=a=0;f=g=h=i=True;S=U=-1;A7={'p':0,'n':0,'b':0,'r':0,'q':0};A8={'p':0,'n':0,'b':0,'r':0,'q':0};AS()
def Az(old_check_turn):
	global C,G,O,c,L;C=1-C
	if W==2:Au()
	G=C if s(C)else-1;Al(old_check_turn,G)
	if not Ak(C):
		if G==C:O='BLACK'if C==0 else'WHITE'
		else:c=True
	L='SELECT PIECE';N()
def BD(move):
	global C,G,O,c;global L;global I;global a
	if move is None:return
	y1=move[0];x1=move[1];y2=move[2];x2=move[3];promotion=move[4]
	if promotion=='.':promotion=None
	Ae();old_check_turn=G;state=t(y1,x1,y2,x2,e,True,promotion)
	if e==1:a+=1
	captured_piece=state[6];A=state[7];B=state[8];D=state[9];E=state[10];I=x1,y1,x2,y2;P(x1,y1);P(x2,y2);T(x1,y1);T(x2,y2)
	if captured_piece!='.'and(A!=y2 or B!=x2):P(B,A)
	if D>=0:P(D,y2);P(E,y2)
	if captured_piece!='.':AR(e)
	if captured_piece!='.'or promotion is not None:AI()
	if e==1:AA()
	if captured_piece=='K':O='WHITE';G=-1;N();return
	if captured_piece=='k':O='BLACK';G=-1;N();return
	C=l;G=C if s(C)else-1;Al(old_check_turn,G)
	if not Ak(C):
		if G==C:O='BLACK'
		else:c=True
	L='SELECT PIECE';N()
def AU():
	M.clear();B(232,236,244);X(0,18,320,210);B(205,185,145);X(114,25,145,145);B(120,80,45)
	for C in K(8):
		A=1 if C%2==0 else 0
		while A<8:X(115+A*18-1,26+C*18-1,19,19);A+=2
	for G in(0,1,6,7):
		for H in K(8):As(H,G)
	B(0,0,0);I='abcdefgh'
	for x in K(8):px=115+x*18+5;D(px,171,I[x])
	for y in K(8):py=26+y*18+1;D(104,py,A4(8-y))
	B(232,236,244);X(0,18,99,209);AQ(0,18,99,209);B(0,0,0);D(5,26,'CHESS');D(5,190,'CLR: MENU');N();B(0,0,0);M.draw_line(100,0,100,209);AR();AI();AA();V(E,F,(255,220,0))
def AC(y1,x1,y2,x2):
	B=C=0
	if x2>x1:B=1
	elif x2<x1:B=-1
	if y2>y1:C=1
	elif y2<y1:C=-1
	x=x1+B;y=y1+C
	while x!=x2 or y!=y2:
		if A[y][x]!='.':return False
		x+=B;y+=C
	return True
def Ag(p,y1,x1,y2,x2,target):
	B=k(x2-x1);C=k(y2-y1)
	if x1==x2 and y1==y2:return False
	if p=='p':
		if x1==x2 and target=='.':
			if y2==y1-1:return True
			if y1==6 and y2==4:
				if A[5][x1]=='.':return True
		if B==1 and y2==y1-1:
			if target!='.':return True
			if x2==S and y2==U:
				if A[y1][x2]=='P':return True
		return False
	if p=='P':
		if x1==x2 and target=='.':
			if y2==y1+1:return True
			if y1==1 and y2==3:
				if A[2][x1]=='.':return True
		if B==1 and y2==y1+1:
			if target!='.':return True
			if x2==S and y2==U:
				if A[y1][x2]=='p':return True
		return False
	if p in'nN':return B==1 and C==2 or B==2 and C==1
	if p in'kK':
		if B<=1 and C<=1:return True
		if C==0 and B==2:return BF(p,y1,x1,y2,x2)
		return False
	if p in'rR':return(x1==x2 or y1==y2)and AC(y1,x1,y2,x2)
	if p in'bB':return B==C and AC(y1,x1,y2,x2)
	if p in'qQ':return(x1==x2 or y1==y2 or B==C)and AC(y1,x1,y2,x2)
	return False
def AL(side):
	B='k'if side==0 else'K'
	for y in K(8):
		for x in K(8):
			if A[y][x]==B:return y,x
def BE(p,y1,x1,y2,x2):
	A=k(x2-x1);B=k(y2-y1)
	if x1==x2 and y1==y2:return False
	if p=='p':return A==1 and y2==y1-1
	if p=='P':return A==1 and y2==y1+1
	if p in'nN':return A==1 and B==2 or A==2 and B==1
	if p in'kK':return A<=1 and B<=1
	if p in'rR':return(x1==x2 or y1==y2)and AC(y1,x1,y2,x2)
	if p in'bB':return A==B and AC(y1,x1,y2,x2)
	if p in'qQ':return(x1==x2 or y1==y2 or A==B)and AC(y1,x1,y2,x2)
	return False
def Ah(y,x,by_side):
	for B in K(8):
		for C in K(8):
			p=A[B][C];D=m(p)if by_side==0 else n(p)
			if D:
				if BE(p,B,C,y,x):return True
	return False
def s(side):
	A=AL(side)
	if A is None:return False
	B=A[0];C=A[1];D=1-side;return Ah(B,C,D)
def BF(p,y1,x1,y2,x2):
	if p=='k':
		side=0;B=7;G='r'
		if y1!=B or x1!=4 or y2!=B:return False
		if x2==6:C=f;D=7;E=[5,6];F=[5,6]
		elif x2==2:C=g;D=0;E=[1,2,3];F=[3,2]
		else:return False
	elif p=='K':
		side=1;B=0;G='R'
		if y1!=B or x1!=4 or y2!=B:return False
		if x2==6:C=h;D=7;E=[5,6];F=[5,6]
		elif x2==2:C=i;D=0;E=[1,2,3];F=[3,2]
		else:return False
	else:return False
	if not C:return False
	if A[B][D]!=G:return False
	for x in E:
		if A[B][x]!='.':return False
	if s(side):return False
	for x in F:
		H=A[B][x];A[B][4]='.';A[B][x]=p;I=s(side);A[B][x]=H;A[B][4]=p
		if I:return False
	return True
def Ai(side,y1,x1,y2,x2):
	p=A[y1][x1];target=A[y2][x2];G=p in'kK'and y1==y2 and k(x2-x1)==2;E=p in'pP'and target=='.'and k(x2-x1)==1 and x2==S and y2==U;H='.';C=-1
	if E:C=y1;H=A[C][x2]
	A[y2][x2]=p;A[y1][x1]='.'
	if E:A[C][x2]='.'
	B=D=-1;F='.'
	if G:
		if x2==6:B=7;D=5
		else:B=0;D=3
		F=A[y1][B];A[y1][D]=F;A[y1][B]='.'
	checked=s(side)
	if G:A[y1][B]=F;A[y1][D]='.'
	if E:A[C][x2]=H
	A[y1][x1]=p;A[y2][x2]=target;return checked
BG=[[None]*14 for A in K(4)];AV=[-1]*4
def BH():
	global H
	if H is not None:
		try:state=Aq[:];H.append(state);return state
		except MemoryError:H=None;gc.collect()
	return Aq
def t(y1,x1,y2,x2,side,update_material=True,promotion_piece=None,search_slot=0,state=None):
	global f,g;global h,i;global S,U
	if update_material:
		if state is None:state=BH()
		state[15]=promotion_piece
	else:state=BG[search_slot]
	p=A[y1][x1];target=A[y2][x2];I=(1 if f else 0)|(2 if g else 0)|(4 if h else 0)|(8 if i else 0);J=-1 if S<0 else S+U*8;K=p in'kK'and y1==y2 and k(x2-x1)==2;G=p in'pP'and target=='.'and k(x2-x1)==1 and x2==S and y2==U;captured_piece=target;C=x2;B=y2
	if G:B=y1;captured_piece=A[B][x2]
	if p=='k':f=g=False
	elif p=='K':h=i=False
	elif p=='r':
		if y1==7 and x1==0:g=False
		elif y1==7 and x1==7:f=False
	elif p=='R':
		if y1==0 and x1==0:i=False
		elif y1==0 and x1==7:h=False
	if captured_piece=='r':
		if B==7 and C==0:g=False
		elif B==7 and C==7:f=False
	elif captured_piece=='R':
		if B==0 and C==0:i=False
		elif B==0 and C==7:h=False
	A[y2][x2]=p;A[y1][x1]='.'
	if G:A[B][C]='.'
	D=E=-1;F='.'
	if K:
		if x2==6:D=7;E=5
		else:D=0;E=3
		F=A[y2][D];A[y2][E]=F;A[y2][D]='.'
	if promotion_piece is not None:A[y2][x2]=promotion_piece.lower()if side==0 else promotion_piece.upper()
	S=U=-1
	if p in'pP'and k(y2-y1)==2:S=x1;U=(y1+y2)//2
	H='.'
	if update_material and captured_piece!='.':H=BB(captured_piece,side)
	if update_material and(captured_piece!='.'or promotion_piece is not None):AS()
	state[0]=p;state[1]=y1;state[2]=x1;state[3]=y2;state[4]=x2;state[5]=target;state[6]=captured_piece;state[7]=B;state[8]=C;state[9]=D;state[10]=E;state[11]=F;state[12]=I;state[13]=J
	if update_material:state[14]=H
	return state
def A1(state,played=False):
	global f,g;global h,i;global S,U;p,y1,x1,y2,x2,target=state[0:6];captured_piece=state[6];D=state[7];E=state[8];F=state[9];H=state[10];I=state[11];A[y1][x1]=p;A[y2][x2]=target
	if captured_piece!='.'and(D!=y2 or E!=x2):A[D][E]=captured_piece
	if F>=0:A[y2][F]=I;A[y2][H]='.'
	B=state[12];f=B&1!=0;g=B&2!=0;h=B&4!=0;i=B&8!=0;C=state[13]
	if C<0:S=U=-1
	else:S=C%8;U=C//8
	if played:
		G=state[14]
		if G!='.':captures=A7 if m(p)else A8;captures[G]-=1
		if played==1:A_(state)
def A_(state):
	A=state[8]if state[8]!=state[4]or state[7]!=state[3]else-1
	for(x,y)in((state[2],state[1]),(state[4],state[3]),(A,state[7]),(state[9],state[3]),(state[10],state[3])):
		if x>=0:P(x,y);T(x,y)
def BI():
	global C,G,L,J,I,a;count=2 if W==1 else 1
	if not H or p(H)<count:L='NO UNDO';N();return
	A=J;old_check_turn=G;J=I=None
	for B in K(count):state=H.pop();A1(state,True)
	C=l if W==1 else n(state[0]);a-=1 if W==1 else C
	if A is not None:T(A[0],A[1])
	if W==2:Au()
	else:V(E,F,(255,220,0))
	if H:
		state=H[-1];I=state[2],state[1],state[4],state[3]
		for(x,y)in((state[2],state[1]),(state[4],state[3])):P(x,y);T(x,y)
	L='SELECT PIECE';B0(old_check_turn)
def B0(old_check_turn):global G;G=C if s(C)else-1;AS();Al(old_check_turn,G);AR();AI();AA();N()
def BJ():global H,b,E,F;A=H;AB();H=A;b=0;AU();V(E,F,Ac(E,F));E=F=-1
def BK(direction):
	global b,C,a,O,c,I;A=b+direction
	if not 0<=A<=p(H):return
	if direction<0:I=None
	else:Ae()
	old_check_turn=G
	if direction<0:state=H[A];A1(state,2)
	else:state=H[b];t(state[1],state[2],state[3],state[4],C,True,state[15],0,state)
	b=A;C=A%2;a=A//2;O='';c=False
	if direction>0 and state[6]in'kK':O='BLACK'if state[6]=='k'else'WHITE'
	elif not Ak(C):
		if s(C):O='BLACK'if C==0 else'WHITE'
		else:c=True
	if A:B=H[A-1];I=B[2],B[1],B[4],B[3]
	A_(state)
	if direction<0 and A:
		for(x,y)in((B[2],B[1]),(B[4],B[3])):P(x,y);T(x,y)
	B0(old_check_turn)
def AM(y1,x1,y2,x2,promotion=0):return y1*8+x1|y2*8+x2<<6|promotion<<12
def BL(move):A=move&63;target=move>>6&63;promotion=move>>12;B='qrbn'[promotion-1]if promotion else'.';return A>>3,A&7,target>>3,target&7,B
def o(moves,side,y1,x1,y2,x2):
	if y2<0 or y2>7 or x2<0 or x2>7:return
	p=A[y1][x1];target=A[y2][x2]
	if target!='.'and AP(p,target):return
	if not Ag(p,y1,x1,y2,x2,target):return
	if Ai(side,y1,x1,y2,x2):return
	if p=='p'and y2==0 or p=='P'and y2==7:moves.append(AM(y1,x1,y2,x2,1));moves.append(AM(y1,x1,y2,x2,2));moves.append(AM(y1,x1,y2,x2,3));moves.append(AM(y1,x1,y2,x2,4))
	else:moves.append(AM(y1,x1,y2,x2))
def Aj(moves,side,y1,x1,directions):
	p=A[y1][x1]
	for direction in directions:
		B=direction[0];C=direction[1];y2=y1+B;x2=x1+C
		while y2>=0 and y2<8 and x2>=0 and x2<8:
			target=A[y2][x2]
			if target!='.'and AP(p,target):break
			o(moves,side,y1,x1,y2,x2)
			if target!='.':break
			y2+=B;x2+=C
def B1(side):
	moves=[]
	for y1 in K(8):
		for x1 in K(8):
			p=A[y1][x1];F=m(p)if side==0 else n(p)
			if not F:continue
			B=p.lower()
			if B=='p':direction=-1 if side==0 else 1;o(moves,side,y1,x1,y1+direction,x1);o(moves,side,y1,x1,y1+2*direction,x1);o(moves,side,y1,x1,y1+direction,x1-1);o(moves,side,y1,x1,y1+direction,x1+1)
			elif B=='n':
				for E in((-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)):o(moves,side,y1,x1,y1+E[0],x1+E[1])
			elif B=='b':Aj(moves,side,y1,x1,((-1,-1),(-1,1),(1,-1),(1,1)))
			elif B=='r':Aj(moves,side,y1,x1,((-1,0),(1,0),(0,-1),(0,1)))
			elif B=='q':Aj(moves,side,y1,x1,((-1,-1),(-1,1),(1,-1),(1,1),(-1,0),(1,0),(0,-1),(0,1)))
			elif B=='k':
				C=-1
				while C<=1:
					D=-1
					while D<=1:
						if D!=0 or C!=0:o(moves,side,y1,x1,y1+C,x1+D)
						D+=1
					C+=1
				o(moves,side,y1,x1,y1,x1-2);o(moves,side,y1,x1,y1,x1+2)
	return moves
def BM(move,ply=-1):
	D=move&63;E=move>>6&63;y1=D>>3;x1=D&7;y2=E>>3;x2=E&7;promotion=move>>12;p=A[y1][x1];target=A[y2][x2];B=0;C=target
	if C=='.'and p in'pP'and x1!=x2:
		if x2==S and y2==U:C=A[y1][x2]
	if C!='.':B+={'p':100,'n':320,'b':330,'r':500,'q':900,'k':20000}[C.lower()]*10;B-={'p':100,'n':320,'b':330,'r':500,'q':900,'k':20000}[p.lower()]
	else:
		F=b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00'[E]-b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00'[D]
		if p.lower()=='n':B+=F*6
		elif p.lower()=='b':B+=F*4
		elif p.lower()in'rq':B+=F
	if promotion:B+={'p':100,'n':320,'b':330,'r':500,'q':900,'k':20000}['qrbn'[promotion-1]]*10
	if p.lower()=='k'and k(x2-x1)==2:B+=50
	if ply>=0 and move==AV[ply]:B+=1000
	return B
def B2(moves,ply=-1):moves[:]=[(BM(move,ply),-A,move)for(A,move)in enumerate(moves)];moves.sort(reverse=True);moves[:]=[item[2]for item in moves]
def BN(p,y,x):
	B=K(y+1,8)if p=='P'else K(y-1,-1,-1);C='p'if p=='P'else'P'
	for px in K(max(0,x-1),min(8,x+2)):
		for py in B:
			if A[py][px]==C:return False
	return True
def BO():
	C=0;G=H=-1;J=L=0;M=0
	for y in K(8):
		for x in K(8):
			p=A[y][x]
			if p=='.':continue
			D=p.lower()
			if p=='k':G=y*8+x
			elif p=='K':H=y*8+x
			if p=='b':J+=1
			elif p=='B':L+=1
			I={'p':100,'n':320,'b':330,'r':500,'q':900,'k':20000}[D]
			if D in'nbrq':M+=I
			E=b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00'[y*8+x];B=0
			if D=='n':B=E*6
			elif D=='b':B=E*4
			elif D=='r':B=E
			elif D=='q':B=E
			elif D=='p':
				if x==3 or x==4:B+=8
				elif x==2 or x==5:B+=3
				F=y-1 if n(p)else 6-y
				if F>0:B+=F*3
				if Z>1 and F>2 and BN(p,y,x):B+=(F+1)*(4 if Z==2 else 7)
			if n(p):C+=I+B
			else:C-=I+B
	if G<0:return 100000
	if H<0:return-100000
	N=b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00'[H]-b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x04\x04\x02\x01\x00\x00\x01\x02\x02\x02\x02\x01\x00\x00\x01\x01\x01\x01\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00'[G]
	if M<900 and Z>1:C+=N*Z*2
	else:C-=N*3
	C+=12*((A[0][1]!='N')+(A[0][6]!='N')+(A[0][2]!='B')+(A[0][5]!='B')-(A[7][1]!='n')-(A[7][6]!='n')-(A[7][2]!='b')-(A[7][5]!='b'));C+=25*((A[0][2]=='K'or A[0][6]=='K')-(A[7][2]=='k'or A[7][6]=='k'));C+=20*((L>=2)-(J>=2));return C
def AN(depth,alpha,beta,side,ply=1):
	F=AL(0);G=AL(1)
	if F is None:return 100000+depth
	if G is None:return-100000-depth
	if depth<=0:return BO()
	moves=B1(side)
	if not moves:
		if s(side):
			if side==0:return 100000+depth
			return-100000-depth
		return 0
	B2(moves,ply)
	if side==1:
		C=-1000000
		for move in moves:
			D=move&63;target=move>>6&63;E=move>>12;promotion='qrbn'[E-1]if E else None;state=t(D>>3,D&7,target>>3,target&7,side,False,promotion,ply);B=AN(depth-1,alpha,beta,0,ply+1);A1(state)
			if B>C:C=B
			if B>alpha:alpha=B
			if beta<=alpha:
				if A[target>>3][target&7]=='.':AV[ply]=move
				break
		return C
	C=1000000
	for move in moves:
		D=move&63;target=move>>6&63;E=move>>12;promotion='qrbn'[E-1]if E else None;state=t(D>>3,D&7,target>>3,target&7,side,False,promotion,ply);B=AN(depth-1,alpha,beta,1,ply+1);A1(state)
		if B<C:C=B
		if B<beta:beta=B
		if beta<=alpha:
			if A[target>>3][target&7]=='.':AV[ply]=move
			break
	return C
def BP(side):
	if side==1:B=(A[1][3]=='P')+(A[1][4]=='P')+(A[0][1]=='N')+(A[0][6]=='N')
	else:B=(A[6][3]=='p')+(A[6][4]=='p')+(A[7][1]=='n')+(A[7][6]=='n')
	return B>=2
def BQ(side,move):
	A=move&63;target=move>>6&63;y1=A>>3;x1=A&7;y2=target>>3;x2=target&7
	if side==1:return y1==1 and y2==3 and x1==x2 and x1 in(3,4)or y1==0 and x1==1 and y2==2 and x2==2 or y1==0 and x1==6 and y2==2 and x2==5
	return y1==6 and y2==4 and x1==x2 and x1 in(3,4)or y1==7 and x1==1 and y2==5 and x2==2 or y1==7 and x1==6 and y2==5 and x2==5
def B3(scored,maximizing,depth=1,side=1,best_move=None,opening=False):
	E=scored[0][1];F=[best_move]
	for C in(True,False):
		if C and not opening:continue
		G=30 if C else AE;A=E-G if maximizing else E+G;D=[item for item in scored if(item[1]>=A if maximizing else item[1]<=A)and(not C or BQ(side,item[0]))]
		while D:
			item=random.choice(D);move,B=item
			if depth>1 and move not in F:H=move&63;target=move>>6&63;I=move>>12;promotion='qrbn'[I-1]if I else None;state=t(H>>3,H&7,target>>3,target&7,side,False,promotion,0);B=AN(depth-1,-1000000,1000000,1-side,1);A1(state);F.append(move);scored[scored.index(item)]=move,B
			if B>=A if maximizing else B<=A:return BL(move)
			D.remove(item)
def BR(depth=Z,side=1):
	moves=B1(side)
	if not moves:return
	for F in K(4):AV[F]=-1
	B2(moves);opening=BP(side);scored=[];best_move=moves[0]
	if side==1:
		C=alpha=-1000000;beta=1000000
		for move in moves:
			D=move&63;target=move>>6&63;E=move>>12;promotion='qrbn'[E-1]if E else None;state=t(D>>3,D&7,target>>3,target&7,side,False,promotion,0);B=AN(depth-1,alpha,beta,0,1)
			if depth==1 and Ah(target>>3,target&7,0):B-={'p':100,'n':320,'b':330,'r':500,'q':900,'k':20000}[A[target>>3][target&7].lower()]//3
			A1(state);scored.append((move,B))
			if B>C:C=B;best_move=move
			if B>alpha:alpha=B
		scored.sort(key=lambda item:item[1],reverse=True);return B3(scored,True,depth,side,best_move,opening and Z<3)
	C=1000000;alpha=-1000000;beta=1000000
	for move in moves:
		D=move&63;target=move>>6&63;E=move>>12;promotion='qrbn'[E-1]if E else None;state=t(D>>3,D&7,target>>3,target&7,side,False,promotion,0);B=AN(depth-1,alpha,beta,1,1)
		if depth==1 and Ah(target>>3,target&7,1):B+={'p':100,'n':320,'b':330,'r':500,'q':900,'k':20000}[A[target>>3][target&7].lower()]//3
		A1(state);scored.append((move,B))
		if B<C:C=B;best_move=move
		if B<beta:beta=B
	scored.sort(key=lambda item:item[1]);return B3(scored,False,depth,side,best_move,opening and Z<3)
def Ak(side):
	for y1 in K(8):
		for x1 in K(8):
			p=A[y1][x1];B=m(p)if side==0 else n(p)
			if B:
				for y2 in K(8):
					for x2 in K(8):
						target=A[y2][x2]
						if x1==x2 and y1==y2:continue
						if target!='.'and AP(p,target):continue
						if Ag(p,y1,x1,y2,x2,target):
							if not Ai(side,y1,x1,y2,x2):return True
	return False
def Al(old_check,new_check):
	if old_check!=-1 and old_check!=new_check:
		A=AL(old_check)
		if A is not None:y=A[0];x=A[1];P(x,y)
	if new_check!=-1 and new_check!=old_check:
		B=AL(new_check)
		if B is not None:y=B[0];x=B[1];P(x,y)
r();B4=True
while B4:
	if W==0:
		if Q==0:Am='1 PLAYER','2 PLAYERS'
		elif Q==1:Am='WHITE','BLACK'
		else:Am='EASY','MEDIUM','HARD'
		Y=AT(R,Am,Ay)
		if Y==45:
			if Q==0:B4=False
			elif Q==1:Q=0;R=0;r()
			else:Q=1;R=l;r()
		else:
			R=Y
			if Q==0 and R==1:W=2;AB();AU()
			elif Q==0:Q=1;R=l;r()
			elif Q==1:l=R;e=1-l;Q=2;R=1;r()
			else:BC();W=1;AB();AU()
		continue
	if w:
		Y=AT(1,('YES','NO'),AK);w=False
		if Y==0:J=None;x=False;W=Q=R=0;r()
		else:N()
		continue
	if b>=0:
		d=Ab()
		if d==45:AB();W=Q=R=0;r()
		elif d in(24,34,26,25):BK(-1 if d in(24,34)else 1)
		continue
	if O!=''or c:
		BS=At();Y=AT(0,BS,AK)
		if Y==1 and H:BJ();continue
		if Y==0:AB();AU()
		else:AB();W=Q=R=l=0;e=1;r()
		continue
	if x:
		Y=AT(q,'qrbn',Ax)
		if Y==45:w=True;N();continue
		q=Y;Y='qrbn'[q];A[z][y]=Y if A0==0 else Y.upper()
		if H:H[-1][15]=A[z][y]
		AS();AI();P(y,z);x=False;y=z=A0=-1;q=0;An=G
		if C==1:a+=1;AA()
		Az(An);continue
	if W==1 and C==e:AF=True;N();BT=BR(Z,e);AF=False;BD(BT);continue
	d=Ab()
	if d==45:w=True;N();continue
	if d==23:BI();continue
	if d==24:
		if E>0:A2=E;A3=F;E-=1;T(A2,A3);V(E,F,(255,220,0));AJ()
	elif d==26:
		if E<7:A2=E;A3=F;E+=1;T(A2,A3);V(E,F,(255,220,0));AJ()
	elif d==25:
		if F>0:A2=E;A3=F;F-=1;T(A2,A3);V(E,F,(255,220,0));AJ()
	elif d==34:
		if F<7:A2=E;A3=F;F+=1;T(A2,A3);V(E,F,(255,220,0));AJ()
	elif d==105:
		if J is None:
			u=A[F][E]
			if u=='.':L='NO PIECE';N()
			elif C==0 and not m(u):L='NOT YOURS';N()
			elif C==1 and not n(u):L='NOT YOURS';N()
			else:J=E,F;L='SELECT TARGET';V(E,F,(255,220,0));N()
		else:
			u=A[J[1]][J[0]];Ao=A[F][E]
			if E==J[0]and F==J[1]:J=None;L='SELECT PIECE';V(E,F,(255,220,0));N()
			elif Ao!='.'and AP(u,Ao):L='OWN PIECE';N()
			elif not Ag(u,J[1],J[0],F,E,Ao):L='ILLEGAL MOVE';N()
			elif Ai(C,J[1],J[0],F,E):L='ILLEGAL MOVE';N()
			else:
				AW=J[0];AX=J[1];j=F;AD=E;Ae();I=AW,AX,AD,j;AO=t(AX,AW,j,AD,C,True);AY=AO[6];B5=AO[7];B6=AO[8];B7=AO[9];BU=AO[10];BV=AY!='.'and(B5!=j or B6!=AD);BW=B7>=0;Ap=False
				if AY=='K':O='WHITE';Ap=True
				elif AY=='k':O='BLACK';Ap=True
				J=None;AJ();P(AW,AX);P(AD,j);T(AW,AX);T(AD,j)
				if BV:P(B6,B5)
				if BW:P(B7,j);P(BU,j)
				if AY!='.':AR(C);AI()
				if Ap:
					if C==1:a+=1;AA()
					G=-1;N()
				elif u=='p'and j==0 or u=='P'and j==7:x=True;y=AD;z=j;A0=C;q=0;N()
				else:
					An=G
					if C==1:a+=1;AA()
					Az(An)
M.clear()