from pygame import *
import sys
import time as Time 
import random



class Pixel(sprite.Sprite):

	def __init__(self,ANCHO,ALTO):

		sprite.Sprite.__init__(self)


		self.image = image.load("pixel.png")

		self.rect = self.image.get_rect()

		self.rect.topleft= [0,0]
		self.vel=self.rect[2]

		self.speed=[self.vel,0]

		self.teclaAnterior=K_RIGHT

		self.ultimaPosicion=[0,0]

		self.ANCHO=ANCHO
		self.ALTO=ALTO


	def contrario(self,evento):


		if self.teclaAnterior==K_UP and evento.key==K_DOWN:
			return True
		elif self.teclaAnterior==K_DOWN and evento.key==K_UP:
			return True
		elif self.teclaAnterior==K_LEFT and evento.key==K_RIGHT:
			return True
		elif self.teclaAnterior==K_RIGHT and evento.key==K_LEFT:
			return True
		else:
			return False




	#def




	def girar(self,evento):

		if not self.contrario(evento):

	
			if evento.key == K_UP:
				self.speed=[0,-self.vel]
			elif evento.key == K_DOWN:
				self.speed=[0,self.vel]

			elif evento.key == K_LEFT:
				self.speed=[-self.vel,0]
			elif evento.key==K_RIGHT:
				self.speed=[self.vel,0]

			self.teclaAnterior=evento.key


			return self.comprobar()



	#def

	def comprobar(self):
		if self.rect.right>self.ANCHO:
			return True
		elif self.rect.bottom>self.ALTO:
			return True

		if self.rect.top<0 or self.rect.left<0:
			return True
		




	def mover(self):

		self.ultimaPosicion=self.rect.center
		self.rect.move_ip(self.speed)
		return self.comprobar()
	#def



#class








class Comida(sprite.Sprite):

	def __init__(self,ANCHO,ALTO):

		sprite.Sprite.__init__(self)


		self.image = image.load("comida.png")
		self.rect = self.image.get_rect()
		self.ANCHO=ANCHO
		self.ALTO= ALTO

		self.rect.center = self.generarPosicion()

	#def


	def generarPosicion(self):

		return [random.randrange(self.rect[2],self.ANCHO-self.rect[2]),random.randrange(self.rect[2],self.ALTO-self.rect[2]),]

	def posicionar(self):

		self.rect.center= self.generarPosicion()

	#def


#class



class Gusano():

	def __init__(self,ANCHO,ALTO):

		
		self.largo=1
		self.cabeza= Pixel(ANCHO,ALTO)
		self.lista= list()

		self.lista.append(self.cabeza)


	def alargar(self):

		pixel =Pixel(self.lista[-1].ultimaPosicion[0],self.lista[-1].ultimaPosicion[1])
		

		self.lista.append(pixel)

	def mover(self,pantalla):

		colision= self.lista[0].mover()


		pantalla.blit(self.cabeza.image,self.cabeza.rect)



		for i in range(self.largo):


			if i!=0:
				


				self.lista[i].ultimaPosicion =self.lista[i].rect.center
				self.lista[i].rect.center=self.lista[i-1].ultimaPosicion
				

				pantalla.blit(self.lista[i].image,self.lista[i].rect)




		return colision

	#def

	

#class


def juego():



	init()
	ANCHO=320*2
	ALTO=240*2
	pantalla = display.set_mode((ANCHO,ALTO))
	display.set_caption("Gusano")

	musicaDisparo =mixer.Sound("disparo.wav")



 
	
	mixer.music.load("kalimba.mp3")
	mixer.music.play(1)
	
	reloj = time.Clock()
	tick=5

	gusano=Gusano(ANCHO,ALTO)
	comida=Comida(ANCHO,ALTO)


	while True:



		reloj.tick(tick)
		pantalla.fill((0,0,0))
		key.set_repeat(1)


		listaeventos= event.get()

		if listaeventos:


			for evento in listaeventos:

				if evento.type == QUIT:
					return
				elif evento.type == KEYDOWN:

					if evento.key==K_SPACE:
						tick=10

						if gusano.largo>1:
							gusano.largo-=1
							gusano.lista.remove(gusano.lista[-1])




					if  gusano.cabeza.girar(evento):
						return

				elif evento.type == KEYUP:

					if evento.key==K_SPACE:

						tick=5
			#for
		#if

		if gusano.mover(pantalla):
			return


		if sprite.collide_rect(gusano.cabeza,comida):
			gusano.largo+=1
			gusano.alargar()
			comida.posicionar()


			musicaDisparo.play()







			for cuerpo in gusano.lista:
				if sprite.collide_rect(cuerpo,comida):
					comida.posicionar()
			
			


		for i in range(gusano.largo):
			if i!=0:
				if sprite.collide_rect(gusano.lista[i],gusano.cabeza):
					return



		pantalla.blit(comida.image,comida.rect)
		display.flip()


	#while
#def



juego()