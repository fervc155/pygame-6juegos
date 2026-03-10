from pygame import *
from pygame.locals import *
import sys
import time as Time
import random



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

	def __init__(self,ANCHO,ALTO,municion,Pistola):

		sprite.Sprite.__init__(self)

		self.image =image.load("cara.png")

		self.rect = self.image.get_rect()


		self.rect.centerx=ANCHO/2
		self.rect.bottom=ALTO-29

		self.pistola=Pistola

		self.ANCHO=ANCHO

		self.municion =municion
		self.HS=15

		self.speed=[0,0]

		self.direccion=0

	#def


	def saltar(self,VS,pos=0,direccion=0):

			
		if pos<0 and self.rect.left >0:
			self.rect.move_ip(-self.HS,-VS)
		elif pos>0 and self.rect.right <self.ANCHO:
			self.rect.move_ip(self.HS,-VS)
		else:
			self.rect.move_ip(0,-VS)


		if direccion!=0:

			evento = event.get()

			if direccion>0:

				evento.key=K_RIGHT
			else:
				evento.key=K_LEFT


			self.mover()






	#def


	def mover(self,evento,HS):


		if evento.key == K_LEFT and self.rect.left>0:
			self.image= image.load("cara_izq.png")
			self.speed=[-HS,0]

			self.direccion=-1

		elif evento.key == K_RIGHT and self.rect.right<self.ANCHO:
			self.image= image.load("cara_der.png")
			self.speed=[HS,0]
			self.direccion=1
		else:
			self.speed=[0,0]
			self.image= image.load("cara.png")

		self.rect.move_ip(self.speed)


	#def

	def generarBala(self,direccionBala):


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

		if direccionBala:
			self.rect.centerx+=25
		else:
			self.rect.centerx-=25
		
		self.direccion=direccionBala

		self.HS=1

		self.speed=[0,0]


	#def


	def mover(self):

		if self.rect.left>640 or self.rect.right<0:
			return True
		else:	

			if self.direccion==True:
				self.speed[0]+=self.HS
			else:
				self.speed[0]-=self.HS

			self.rect.move_ip(self.speed)

		return False

	#def



#class 


class Pistola(sprite.Group):

	def __init__(self,pantalla):

		sprite.Group.__init__(self)
		self.CantidadBalas=0
		self.pantalla=pantalla


	def anadir(self,bala):
		
		self.add(bala)
		self.CantidadBalas+=1



	def disparar(self):


		for bala in self:
			if bala.mover():
				self.remove(bala)
				self.CantidadBalas-=1

			self.pantalla.blit(bala.image,bala.rect)



#class



class Enemigo(sprite.Sprite):


	def __init__(self,ANCHO,ALTO,pantalla):


		sprite.Sprite.__init__(self)


		self.image = image.load("enemigo.png")
		self.rect = self.image.get_rect()

		self.random = random.randrange(0,100)%2
		self.ANCHO=ANCHO
		self.pistola=Pistola(pantalla)

		if self.random==0:
			self.rect.centerx=-30

		else:
			self.rect.centerx=ANCHO+30

		self.rect.bottom= random.randrange(ALTO/2,ALTO-30)




		self.HS=5

		self.speed=[0,0]


	#def
	def generarBala(self,direccionBala):


		bala= Bala(self.rect.center,direccionBala)
		

		return bala



	def mover(self):

		if self.rect.centerx<200 and self.rect.centerx>100:
			print("yes")
			self.pistola.anadir(self.generarBala(True))



		if  self.random==0:
			self.speed[0]=self.HS

			if self.rect.left>self.ANCHO:
				return True
		else:

			if self.rect.right<0:
				
				return True
		


			self.speed[0]=-self.HS




		self.rect.move_ip(self.speed)
		return False



	#def






#class



class Ejercito(sprite.Group):


	def __init__(self,ANCHO,ALTO,pantalla):


		sprite.Group.__init__(self)

		self.ALTO=ALTO
		self.ANCHO=ANCHO
		self.pantalla=pantalla
		self.cantidad=0


	def generar(self):

		enemigo =Enemigo(self.ANCHO,self.ALTO,self.pantalla)

		self.add(enemigo)

		self.cantidad+=1


	def mover(self,pistola):

		for enemigo in self:

			if enemigo.mover():
				self.remove(enemigo)
				self.cantidad-=1
			self.pantalla.blit(enemigo.image,enemigo.rect)

			balasEliminadas= sprite.spritecollide(enemigo,pistola,False)

			if balasEliminadas:
				bala=balasEliminadas[0]
				pistola.remove(bala)
				self.remove(enemigo)
				self.cantidad-=1

	def disparar(self):

		for enemigo in self:
			enemigo.pistola.disparar()







	#def


#class





def juego(mejorTiempo):



	init()

	ANCHO=640
	ALTO=480
	pantalla = display.set_mode((ANCHO,ALTO))
	display.set_caption("Shooter")

	suelo = Suelo(ANCHO,ALTO)
	pistola = Pistola(pantalla)
	jugador = Personaje(ANCHO,ALTO,300,pistola)
	
	ejercito = Ejercito(ANCHO,ALTO,pantalla)



	distanciaSalto=20
	velocidad=distanciaSalto
	saltando=True

	speed=1
	aceleracion=0.5
	key.set_repeat(1)


	reloj = time.Clock()

	estatico=0
	direccionBala=True
	activarCicloSalto=False
	AgregarEnemigo=True

	contadorAgregarEnemigo=0
	contadorTiempo=0
	tiempo=0

	direccion= jugador.direccion





	while True:


		reloj.tick(60)


		pantalla.fill((0,0,0))

		if AgregarEnemigo:
			ejercito.generar()
			AgregarEnemigo=False

		else:
			contadorAgregarEnemigo+=1

		if contadorAgregarEnemigo==30:
			AgregarEnemigo=True
			contadorAgregarEnemigo=0

		if contadorTiempo%60==0:
			tiempo+=1

		contadorTiempo+=1




		if ejercito.cantidad>0:
			ejercito.mover(jugador.pistola)



		listaevento = event.get()

		if activarCicloSalto:





			velocidad-=1
			jugador.saltar(velocidad,direccion)


			if sprite.collide_rect(jugador,suelo)!=1:		

											

				if saltando:


					if velocidad==1:
						saltando=False
				else:


					if velocidad==-distanciaSalto+1:
						saltando=True


				for evento in event.get():
					if evento.type == KEYDOWN:
						jugador.mover(evento,10)
						direccion=jugador.direccion


		


			else:
				activarCicloSalto=False
				velocidad=distanciaSalto



		#cicloSalto






		if listaevento:


			for evento in listaevento:
				if evento.type == QUIT:
					sys.exit()
				elif evento.type == KEYDOWN:
					

					if evento.key ==K_SPACE:


						activarCicloSalto=True
						speed=1

					elif evento.key == K_z:


						jugador.image= image.load("cara_feliz.png")
						
						jugador.pistola.anadir(jugador.generarBala(direccionBala))

					else:




						speed+=aceleracion
						jugador.mover(evento,speed)
						direccion=jugador.direccion

						if evento.key==K_LEFT:
							estatico=-1
							direccionBala=False
						elif evento.key== K_RIGHT:
							estatico=1
							direccionBala=True



	 	

				else:
					speed=1
					estatico=0
					jugador.image = image.load("cara.png")
					direccion=0



		if sprite.spritecollide(jugador,jugador.pistola,False):
			jugador.image = image.load("cara_muerto.png")


		if sprite.spritecollide(jugador,ejercito,False):
			Time.sleep(1/10)
			return tiempo




		if jugador.pistola.CantidadBalas>0:
			jugador.pistola.disparar()

		if contadorTiempo%60==0:
			ejercito.disparar()






		fuente = font.SysFont("Consolas",18)
		texto= fuente.render("Tiempo: "+str(tiempo),True,(255,255,255))
		texto_Rect = texto.get_rect()
		texto_Rect.left=15
		texto_Rect.bottom=ALTO-5


		texto_mejor = fuente.render("Mejor Tiempo: "+str(mejorTiempo),True,(255,255,255))
		mejor_rect= texto_mejor.get_rect()
		mejor_rect.right=ANCHO-15
		mejor_rect.bottom=ALTO-5










		pantalla.blit(suelo.image,suelo.rect)

		pantalla.blit(jugador.image,jugador.rect)

		pantalla.blit(texto,texto_Rect)
		pantalla.blit(texto_mejor,mejor_rect)

		display.flip()

	#while


		

#def



def menu():
	mejorTiempo=0
	while True:
		tiempo= juego(mejorTiempo)
		if tiempo>mejorTiempo:
			mejorTiempo=tiempo


#def


menu()


