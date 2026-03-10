from pygame import *
import sys
import time as Time



class Fondo(sprite.Sprite):

	def __init__(self,ANCHO,ALTO):

		sprite.Sprite.__init__(self)

		self.image = image.load("fondo.png")
		self.rect = self.image.get_rect()
		self.rect.center = [ANCHO/2,ALTO/2]

		self.ANCHO=ANCHO
		self.ALTO=ALTO


		self.speed=[0,0]

		self.vel=5;

	#def

	def mover(self,evento):


		if evento.key== K_RIGHT and self.rect.right >self.ANCHO:
			self.speed=[-self.vel,0]
		elif evento.key == K_LEFT and self.rect.left <0:
			self.speed=[self.vel,0]
		elif evento.key == K_UP and self.rect.top <0:
			self.speed=[0,self.vel]
		elif evento.key == K_DOWN and self.rect.bottom >self.ALTO:
			self.speed=[0,-self.vel]
		else:
			self.speed=[0,0]

		self.rect.move_ip(self.speed)

#class




class Personaje(sprite.Sprite):


	def __init__(self,ANCHO,ALTO,jugador=True):

		sprite.Sprite.__init__(self)


		self.jugador = jugador

		self.salud=100





		self.derecha = list()
		self.abajo = list()
		self.izquierda = list()
		self.arriba= list()




		self.ultimaDireccion=K_RIGHT


		for i in range(8):
			Imagen = image.load("sprites/derecha{}.png".format(i+1)).convert_alpha()
			self.derecha.append(Imagen)

			Imagen = image.load("sprites/abajo{}.png".format(i+1)).convert_alpha()
			self.abajo.append(Imagen)

			Imagen = image.load("sprites/izquierda{}.png".format(i+1)).convert_alpha()
			self.izquierda.append(Imagen)


			Imagen = image.load("sprites/arriba{}.png".format(i+1)).convert_alpha()
			self.arriba.append(Imagen)






		self.rect = self.derecha[0].get_rect()

		self.ImagenVisible=self.derecha[0]
		self.controlador=0;


		self.rect.center= ANCHO/2,ALTO/2

		self.rectViejo=self.rect




		self.vel=5

		self.tocoFondo= False






	#derf


	def caminar(self,evento,pantalla,fondo):

		if evento :





			if evento.key==K_RIGHT and  fondo.rect.right>fondo.ANCHO:

				self.aumentarControlador()

				self.ImagenVisible=self.derecha[self.controlador]

			elif evento.key ==K_DOWN and fondo.rect.bottom>fondo.ALTO:

				self.aumentarControlador()
				self.ImagenVisible=self.abajo[self.controlador]


			elif evento.key ==K_UP and fondo.rect.top<0:

				self.aumentarControlador()
				self.ImagenVisible=self.arriba[self.controlador]


			elif evento.key ==K_LEFT  and fondo.rect.left<0:




				self.aumentarControlador()
				self.ImagenVisible=self.izquierda[self.controlador]

			else:

				self.tocoFondo=True
				return False





			self. ultimaDireccion=evento.key
			
		else:


			self.aumentarControlador()

			self.ImagenVisible=self.derecha[self.controlador]




		#if self.jugador:
		#	self.centrar()
		
		pantalla.blit(self.ImagenVisible,self.rect)
		return True



	#def

	def avanzar(self,evento,pantalla,fondo):





		if evento.key==K_RIGHT and self.rect.right<=fondo.ANCHO:




			self.aumentarControlador()

			self.ImagenVisible=self.derecha[self.controlador]



			self.rect.center=[self.rect.center[0]+self.vel,self.rect.center[1]]

		elif evento.key ==K_DOWN and self.rect.bottom<=fondo.ALTO:

			self.aumentarControlador()
			self.ImagenVisible=self.abajo[self.controlador]



			self.rect.center=[self.rect.center[0],self.rect.center[1]+self.vel]


		elif evento.key ==K_UP and self.rect.top>=0 :

			self.aumentarControlador()
			self.ImagenVisible=self.arriba[self.controlador]



			self.rect.center=[self.rect.center[0],self.rect.center[1]-self.vel]	



		elif evento.key ==K_LEFT and self.rect.left>=0:


			self.rect.center=[self.rect.center[0]-self.vel,self.rect.center[1]]	





			self.aumentarControlador()
			self.ImagenVisible=self.izquierda[self.controlador]


		else:
			self.speed=[0,0]



		pantalla.blit(self.ImagenVisible,self.rect)


		if self.rect.bottom<(fondo.ALTO/3)*2 and self.rect.top>fondo.ALTO/3 and self.rect.right<(fondo.ANCHO/4)*3 and self.rect.left>fondo.ANCHO/4:
			
			self.tocoFondo=False



			




	#def


	def estatico(self,pantalla):

		if self.ultimaDireccion==K_RIGHT:
			self.ImagenVisible=self.derecha[4]

		elif self.ultimaDireccion ==K_DOWN:
			self.ImagenVisible=self.abajo[4]

		elif self.ultimaDireccion ==K_UP:
			self.ImagenVisible=self.arriba[4]

		elif self.ultimaDireccion ==K_LEFT:
			self.ImagenVisible=self.izquierda[4]



		if self.jugador:
			self.rect= self.ImagenVisible.get_rect()
			self.rect.center = self.rectViejo.center

		pantalla.blit(self.ImagenVisible,self.rect)

	def aumentarControlador(self):
		self.controlador+=1

		if self.controlador==8:
			self.controlador=0
	#end



	def atacar(self,pantalla):


		self.ImagenVisible=image.load("cara_atacar.png")

		self.rectViejo= self.rect

		self.rect =self.ImagenVisible.get_rect()

		self.rect.center= self.rectViejo.center





		pantalla.blit(self.ImagenVisible,self.rect)







#class


def nivel1():

	ANCHO=640
	ALTO=480
	init()

	pantalla=display.set_mode((ANCHO,ALTO))
	display.set_caption("Nivel 1")
	reloj = time.Clock()


	key.set_repeat(1)


	fondo = Fondo(ANCHO,ALTO)

	jugador = Personaje(ANCHO,ALTO)

	enemigo = Personaje(0,0,False)
	Atacar=False




	estatico=True

	while True:


		enemigo.rect.center= [fondo.rect.centerx,fondo.rect.centery]

		reloj.tick(30)

		pantalla.blit(fondo.image,fondo.rect)


		listaeventos = event.get()

		if listaeventos:

			for evento in listaeventos:

				if evento.type == QUIT:
					sys.exit()

				elif evento.type == KEYDOWN:

					if evento.key ==K_c:
						sys.exit()

					elif evento.key == K_UP or evento.key ==K_DOWN or evento.key == K_LEFT or evento.key == K_RIGHT:
						
						
						
						if jugador.tocoFondo :
							jugador.avanzar(evento,pantalla,fondo)

						else:

							fondo.mover(evento)

							jugador.caminar(evento,pantalla,fondo)

						jugador.rectViejo.center=jugador.rect.center
						

					elif evento.key == K_SPACE:
						jugador.atacar(pantalla)
						if sprite.collide_rect(jugador,enemigo):

							enemigo.salud-=1;

							print(enemigo.salud)

							if enemigo.salud<1:
								print("GANASTE")
								return



							print("xD")

		
						Atacar=True

					estatico=False


					


				elif evento.type == KEYUP:

					jugador.controlador=0
				
					Atacar=False
					estatico=True
					


		#if



		if estatico:
			jugador.estatico(pantalla)

		

		enemigo.estatico(pantalla)



		if sprite.collide_rect(jugador,enemigo) and not Atacar:


			enemigo.atacar(pantalla)
			
			jugador.salud-=1
			print(": 0", jugador.salud)

			if jugador.salud<1:
				jugador.salud=1
				print("MUERTO")

				return

		

		display.flip()

	#wile





#def
