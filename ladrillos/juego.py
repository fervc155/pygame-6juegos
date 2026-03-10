from pygame import *
import sys
import time as Time


init()
false=False
true=True
ANCHO =640
ALTO =480

pantalla = display.set_mode((ANCHO,ALTO))
reloj= time.Clock()


display.set_caption("LADRILLOS")
color_azul=(0,0,0)
vidas=3

class paleta(sprite.Sprite):

	def __init__(self):
		sprite.Sprite.__init__(self)

		self.image= image.load("barra.png")

		self.rect= self.image.get_rect()

		#self.rect.centerx= ANCHO/2
		#self.rect.centery= ALTO/2

		self.rect.center=(ANCHO/2,ALTO-30)


		self.speed =[0,0]

		self.Hspeed=5;
		self.Vspeed=5;


	#def



	def update(self,event,VS,HS):

		self.Hspeed=HS
		self.Vspeed=VS


		if event.key == K_LEFT and self.rect.left >0:
			self.speed=[-self.Hspeed,0]
		elif event.key ==K_RIGHT and self.rect.right < ANCHO:
			self.speed=[self.Hspeed,0]

		elif event.key ==K_UP and self.rect.top >0:
			self.speed=[0,-self.Vspeed]

		elif event.key ==K_DOWN and self.rect.bottom <ALTO:
			self.speed=[0,self.Vspeed]		
		

		else:
			self.speed=[0,0]

		self.rect.move_ip(self.speed)
	#def





#class

class bolita(sprite.Sprite):

	def __init__(self,x,y):
		sprite.Sprite.__init__(self)

		self.image= image.load("bolita.png")

		self.rect= self.image.get_rect()

		#self.rect.centerx= ANCHO/2
		#self.rect.centery= ALTO/2

		self.rect.center=(320,240)


		self.speed =[x,y]


	#def


	def update(self):

		if(self.rect.top <=0):
			self.speed[1]= -self.speed[1]
		elif(self.rect.right>=ANCHO or self.rect.left<=0):
			self.speed[0]= -self.speed[0]

		self.rect.move_ip(self.speed)


	#def



#end class






class ladrillo(sprite.Sprite):

	def __init__(self,x,y):
		sprite.Sprite.__init__(self)

		self.image= image.load("ladrillo.png")

		self.rect= self.image.get_rect()

		self.rect.center=(x,y)
		


	#def


#class


class muro(sprite.Group):

	def __init__(self,cantidad):
		sprite.Group.__init__(self)

		x,y=40,20

		for i in range(cantidad):
			ladrillo1= ladrillo(x,y)
			self.add(ladrillo1)


			x+=40
			if (x>ANCHO-40):
				x=40
				y+=20
			#if
		#for

	#def

#class


class escena:


	def __init__(self):
		"inicializacion"
		self.proximaEscena=false
		self.jugando=true

		pass

	def leer_eventos(self,eventos):
		"lee la lista de todos los eventos"
		pass

	def dibujar(self,pantalla):
		pass

	def cambiarEscena(self,escena):
		self.proximaEscena=escena


def juego_Terminado():
	fuente= font.SysFont("arial",72)
	texto= fuente.render("juego terminado",True,(255,255,255))
	texto_rect =texto.get_rect()
	texto_rect.center = [ANCHO/2,ALTO/2]
	pantalla.blit(texto,texto_rect)
	display.flip()

	Time.sleep(3)
	sys.exit()

#end


class director:


	def __init__(self,titulo="",res=(ANCHO,ALTO)):
		init()

		pantalla = display.set_mode((ANCHO,ALTO))
		display.set_caption("juego de ladrillos")


		reloj = time.Clock()
		self.escena= None
		self.escenas={}

	def ejecutar(self,escena_inicial,fps=60):
		self.escena=self.escenas[escena_inicial]
		jugando=true
		while jugando:
			self.reloj.tick(fps)
			eventos=event.get()

			for evento in eventos:

				if evento.type==QUIT:
					jugando=false

			self.escena.leer_eventos(eventos)
			self.escena.actualizar()
			self.escena.dibujar(self.pantalla)


			self.elegirEscena(self.escena.proximaEscena)

			if jugando:
				jugando=self.escena.jugando

			display.flip()

		Time.sleep(3)


	def  elegirEscena(self,proximaEscena):
		if proximaEscena:
			if proximaEscena not in self.escenas:
				self.agregarEscena(proximaEscena)
			self.escena=self.escenas[proximaEscena]

	def agregarEscena(self,escena):
		escenaClase= 'Escena'+escena
		escenaobj = globals()[escenaClase]
		self.escenas[escena]= escenaobj()




#class


class Nivel1(escena):

	def __init__(self):
		escena.__init__(self)

		self.bolita= bolita(3,3)
		self.paleta=paleta()
		self.muro =muro(50)
		self.mostrarPuntuacion=0
		self.vidas=3
		self.esperando_saque=true






def mostrarPuntuacion():
	fuente= font.SysFont("Consolas",14)
	texto= fuente.render(str(puntuacion).zfill(5),True,(255,255,255))
	texto_rect =texto.get_rect()
	texto_rect.center = [20,ALTO-20]
	pantalla.blit(texto,texto_rect)
#end



def mostrarvidas():
	fuente= font.SysFont("Consolas",14)
	texto= fuente.render(str(vidas).zfill(5),True,(255,255,255))
	texto_rect =texto.get_rect()
	texto_rect.center = [ANCHO-20,ALTO-20]
	pantalla.blit(texto,texto_rect)
#end

bolita=bolita(3,3)
paleta = paleta()
muro=muro(30)
speed=.5
vs,hs=0,0
repeat=1
key.set_repeat(repeat)
colisionado=False
puntuacion=0;
esperando_saque=true





while True:

	reloj.tick(60)
	for evento in event.get():
		if evento.type == QUIT:
			sys.exit()
		elif evento.type == KEYDOWN:
			vs+=speed
			hs+=speed
			paleta.update(evento,vs,hs)

			if esperando_saque and evento.key==K_SPACE:
				esperando_saque=false
				if bolita.rect.centerx <ANCHO /2:
					bolita.speed =[3,-3]
				else:
					bolita.speed=[-3,-3]

		else:
			vs,hs=0,0
		#if
	#for
	pantalla.fill(color_azul)
	mostrarPuntuacion()
	mostrarvidas()

	if colisionado:
		bolita.speed[1]=bolita.speed[1]-40
		colisionado=False


	if not esperando_saque:
		bolita.update()
	else:
		bolita.rect.midbottom= paleta.rect.midtop


		
	if (sprite.collide_rect(bolita,paleta)):
		cx= bolita.rect.centerx
		if cx< paleta.rect.left or cx> paleta.rect.right:
			bolita.speed[0]=- bolita.speed[0]
		else:	
			bolita.speed[1]=- bolita.speed[1]
	
		
		vs,hs=1,1
	#if

	lista =sprite.spritecollide(bolita,muro,False)
	if lista:
		ladrilloE= lista[0]
		cx= bolita.rect.centerx
		if cx< ladrilloE.rect.left or cx> ladrilloE.rect.right:
			bolita.speed[0]=- bolita.speed[0]
		else:	
			bolita.speed[1]=- bolita.speed[1]
		puntuacion+=1

		muro.remove(ladrilloE)

		print("puntuacion: ",puntuacion)
		if (puntuacion==30):
			print("JUEGO TERMINADO")
			juego_Terminado()
			


	if( bolita.rect.top>ALTO):
		vidas-=1
		esperando_saque=true
		if (vidas==0):
			print("JUEGO TERMINADO")
			juego_Terminado()
		#end
	#end





	pantalla.blit(bolita.image,bolita.rect)
	pantalla.blit(paleta.image,paleta.rect)
	muro.draw(pantalla)
	display.flip()
#while






