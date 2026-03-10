from pygame import *
from pygame.locals import *
import sys
import time as Time




class Suelo(sprite.Sprite):

	def __init__(self,ANCHO,ALTO):
		sprite.Sprite.__init__(self)




		self.image = image.load("barra.png")
		self.rect = self.image.get_rect()

		self.rect.bottom=ALTO
		self.rect.left=0
	#def





#class






class Personaje(sprite.Sprite):

	def __init__(self,ANCHO,ALTO,municion):

		sprite.Sprite.__init__(self)

		self.image =image.load("bolita.png")

		self.rect = self.image.get_rect()


		self.rect.centerx=ANCHO/2
		self.rect.bottom=ALTO-29

		self.ANCHO=ANCHO

		self.municion =municion

		self.speed=[0,0]

	#def


	def saltar(self,VS,pos=0):

			
		if pos<0 and self.rect.left >0:
			self.rect.move_ip(-10,-VS)
		elif pos>0 and self.rect.right <self.ANCHO:
			self.rect.move_ip(10,-VS)
		else:
			self.rect.move_ip(0,-VS)






	#def


	def mover(self,evento,HS):


		if evento.key == K_LEFT and self.rect.left>0:
			self.speed=[-HS,0]
		elif evento.key == K_RIGHT and self.rect.right<self.ANCHO:
			self.speed=[HS,0]
		else:
			self.speed=[0,0]

		self.rect.move_ip(self.speed)


	#def

	def disparar(self,direccionBala):


		bala= Bala(self.rect.center,direccionBala)
		self.municion-=1

		return bala



	#def



#class




class Bala(sprite.Sprite):

	def __init__(self,center,direccionBala):

		sprite.Sprite.__init__(self)


		self.image= image.load("bala.png")
		self.rect = self.image.get_rect()
		self.rect.center=center
		self.direccion=direccionBala

		self.HS=5

		self.speed=[0,0]


	#def


	def mover(self):

		if self.rect.left>640 or self.rect.right<0:
			del(self)
		else:	

			if self.direccion==True:
				self.speed[0]=self.HS
			else:
				self.speed[0]=-self.HS

			self.rect.move_ip(self.speed)



#class 


class Pistola(sprite.Group):

	def __init__(self,pantalla):

		sprite.Group.__init__(self)
		self.CantidadBalas=0
		self.pantalla=pantalla


	def anadir(self,bala):
		
		self.add(bala)
		self.CantidadBalas+=1



	def mover(self):


		for bala in self:
			bala.mover()

			self.pantalla.blit(bala.image,bala.rect)


def juego():



	init()



	ANCHO=640
	ALTO=480
	pantalla = display.set_mode((ANCHO,ALTO))
	display.set_caption("Shooter")

	suelo = Suelo(ANCHO,ALTO)
	jugador = Personaje(ANCHO,ALTO,300)
	pistola = Pistola(pantalla)



	distanciaSalto=20
	velocidad=distanciaSalto
	saltando=True

	speed=1
	aceleracion=0.5
	key.set_repeat(1)


	reloj = time.Clock()


	def saltar(velocidad,speed,aceleracion,jugador,suelo,saltando,distanciaSalto,estatico,pistola):

	

		velocidad-=1
		jugador.saltar(velocidad)



		while not sprite.collide_rect(jugador,suelo):
			reloj.tick(60)
						

						


			velocidad-=1
			jugador.saltar(velocidad,estatico)

			if saltando:


				if velocidad==1:
					saltando=False
			else:


				if velocidad==-distanciaSalto+1:
					saltando=True
					velocidad=distanciaSalto





			for evento in event.get():
				if evento.type == KEYDOWN:

					jugador.mover(evento,10)

					
					pistola.anadir(jugador.disparar(direccionBala))







			if pistola.CantidadBalas>0:
				pistola.mover()





			pantalla.fill((0,0,0))

			pantalla.blit(suelo.image,suelo.rect)


			pantalla.blit(jugador.image,jugador.rect)
			display.flip()



		
		#while

	#end


	estatico=0
	direccionBala=True




	while True:


		reloj.tick(60)

		pantalla.fill((0,0,0))


		listaevento = event.get()

		if listaevento:


			for evento in listaevento:
				if evento.type == QUIT:
					return
				elif evento.type == KEYDOWN:
					

					if evento.key ==K_SPACE:

						saltar(velocidad,speed,aceleracion,jugador,suelo,saltando,distanciaSalto,estatico,pistola)
						speed=1

					elif evento.key == K_z:


						print(jugador.municion)
						
						pistola.anadir(jugador.disparar(direccionBala))

					else:
						



						speed+=aceleracion
						jugador.mover(evento,speed)

						if evento.key==K_LEFT:
							estatico=-1
							direccionBala=False
						elif evento.key== K_RIGHT:
							estatico=1
							direccionBala=True



	 	

				else:
					speed=1
					estatico=0




		if pistola.CantidadBalas>0:
			pistola.mover()


		pantalla.blit(suelo.image,suelo.rect)

		pantalla.blit(jugador.image,jugador.rect)
		display.flip()

	#while


		

#def




juego()
