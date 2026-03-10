
from pygame import *
import sys
import time as Time
import random



class Cara(sprite.Sprite):

	def __init__(self,ANCHO,ALTO):


		sprite.Sprite.__init__(self)


		self.image = image.load("cara.png")

		self.rect= self.image.get_rect()

		self.ANCHO=ANCHO;
		self.ALTO=ALTO

		self.rect.center=[ANCHO/4,ALTO/2]

		self.speed=[0,0]

	#def


	def update(self,evento,SPEED,teclaDerecha):


		if evento.key == K_UP and self.rect.top >=0 :
			
			if teclaDerecha:
				self.image=image.load("cara_der_arriba.png")
			else:
				self.image=image.load("cara_izq_arriba.png")
			
			

			self.speed=[0,-SPEED]
		
		elif evento.key ==K_DOWN and self.rect.bottom <=self.ALTO:
			
			if teclaDerecha:
				self.image=image.load("cara_der_abajo.png")
			else:
				self.image=image.load("cara_izq_abajo.png")

			self.speed=[0,SPEED]

		elif evento.key == K_LEFT and self.rect.left >=0:
			
			self.image=image.load("cara_izq.png")
			self.speed=[-SPEED,0]
			
		elif evento.key == K_RIGHT and self.rect.right <=self.ANCHO:

			self.image=image.load("cara_der.png")			
			self.speed=[SPEED,0]
		else:

			self.image=image.load("cara.png")
			self.speed=[0,0]

			

		self.rect.move_ip(self.speed)	







	#def

#class




class Fruta(sprite.Sprite):

	def __init__(self,ANCHO,ALTO):

		sprite.Sprite.__init__(self)


		self.image = image.load("fruta.png")

		self.rect = self.image.get_rect()


		self.rect.center=[random.randrange(self.rect[2]/2,ANCHO-self.rect[2]/2),random.randrange(self.rect[3]/2,ALTO-self.rect[3]/2)]


	#def



class Arbol(sprite.Group):


	def __init__(self,CANTIDAD,ANCHO,ALTO):
		sprite.Group.__init__(self)

		for i in range(CANTIDAD):

			fruta= Fruta(ANCHO,ALTO)
			self.add(fruta)
	#def

#class


class Enemigo(sprite.Sprite):

	def __init__(self,ANCHO,ALTO):

		sprite.Sprite.__init__(self)


		self.image = image.load("enemigo.png")
		self.rect = self.image.get_rect()

		self.ANCHO=ANCHO
		self.ALTO=ALTO

		self.v=3   #velocidad


		self.random=[random.randrange(1,100),random.randrange(1,100)]

		if self.random[0]%2==0 and self.random[1]%2==0:

			self.speed=[self.v,self.v]
		

		elif self.random[0]%2==1 and self.random[1]%2==1:

			self.speed=[-self.v,-self.v]

		elif self.random[0]%2==0 and self.random[1]%2==1:

			self.speed=[self.v,-self.v]

		else:
			self.speed=[-self.v,self.v]

		
		self.rect.center=[random.randrange(ANCHO/2,ANCHO-self.rect[2]/2),random.randrange(self.rect[3]/2,ALTO-self.rect[3]/2)]

	#def

	def update(self):
		
		if self.rect.top <=0 or self.rect.bottom >= self.ALTO:
			self.speed[1]=-self.speed[1]

		elif self.rect.left <=0 or self.rect.right >=self.ANCHO:
			self.speed[0]=-self.speed[0]


		self.rect.move_ip(self.speed)

	#def




#class


class Ejercito(sprite.Group):
	def __init__(self,CANTIDAD,ANCHO,ALTO):
		sprite.Group.__init__(self)
		

		self.CANTIDAD=CANTIDAD
		for i in range(CANTIDAD):

			enemigo =Enemigo(ANCHO,ALTO)
			self.add(enemigo)


	#end



	def update(self):

		for enemigo in self:
			enemigo.update()


	#end

#class






def juego(enemigos,frutas,puntosGanados,background):

	#variables de entorno



	true = True
	false = False
	ANCHO=640
	ALTO=480
	init()
	colorFondo=0,0,255

	reloj= time.Clock()
	pantalla=display.set_mode((ANCHO,ALTO))


	#variables del juego

	speed=0.5
	aceleracion=1
	puntos=0
	
	jugador=Cara(ANCHO,ALTO)
	arbol=Arbol(frutas,ANCHO,ALTO)
	ejercito=Ejercito(enemigos,ANCHO,ALTO)
	key.set_repeat(1)
	teclaDerecha=true



	while True:


		reloj.tick(90)


		pantalla.blit(background,(0,0))




		for evento in event.get():
			if evento.type == QUIT:
				sys.exit()

			elif evento.type == KEYDOWN:





				aceleracion+=speed
				jugador.update(evento,aceleracion,teclaDerecha)
				
				if evento.key== K_RIGHT:

					teclaDerecha=True
				elif evento.key==K_LEFT:
					teclaDerecha=false
			else:
				aceleracion=1



		lista =sprite.spritecollide(jugador,arbol,False)
		
		if lista:


			for fruta in lista:


				puntos+=1
				puntosGanados+=1
				print(puntos)
				if puntos==frutas:

					rect= jugador.rect
					jugador.image= image.load("cara_feliz.png")
					pantalla.blit(jugador.image,rect)

					display.flip()
					print("JUEGO TERMINAD : )")
					return True,puntosGanados

				arbol.remove(fruta)


		if sprite.spritecollide(jugador,ejercito,false):
			rect=jugador.rect
			jugador.image= image.load("cara_muerto.png")

			pantalla.fill((255,0,0))
			pantalla.blit(jugador.image,rect)
			ejercito.draw(pantalla)
			display.flip()

			Time.sleep(.1)

			
			pantalla.blit(background,(0,0))



			
			pantalla.blit(jugador.image,rect)

			ejercito.draw(pantalla)


			display.flip()

			print("PERDISTE")
			return false,0




		ejercito.update()

		pantalla.blit(jugador.image,jugador.rect)
		
		arbol.draw(pantalla)
		ejercito.draw(pantalla)

		fuente= font.SysFont("Consolas",18)
		nivel=fuente.render("Nivel: "+ str(enemigos),true,(255,255,255))


		puntosP=fuente.render("Puntos: "+str(puntosGanados),true,(255,255,255))
		puntosP_rect=puntosP.get_rect()
		puntosP_rect.left=20
		puntosP_rect.centery=ALTO-40


		nivel_rect=nivel.get_rect()
		nivel_rect.left=20
		nivel_rect.centery=ALTO-20

		pantalla.blit(nivel,nivel_rect)
		pantalla.blit(puntosP,puntosP_rect)

		display.flip()





	#while











#end






def menu():
	
	enemigos=0
	frutas=2
	puntosGanados=0

	background=image.load("fondo.jpg")

	while True:
		continuar,puntosGanados= juego(enemigos,frutas,puntosGanados,background)
		if continuar:
			enemigos+=1

		Time.sleep(3)




#end

menu()