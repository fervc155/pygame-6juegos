from pygame import *
import sys
import random
import time as Time

false=False
true=True

init()


ANCHO=640
ALTO=480

pantalla = display.set_mode((ANCHO,ALTO))
reloj= time.Clock()

display.set_caption("PING PONG")

colorFondo=(0,0,0)
goll=true





class Barra(sprite.Sprite):

	def __init__(self,an,al,jugador=false):

		sprite.Sprite.__init__(self)
		self.image = image.load("barra.png")

		self.rect = self.image.get_rect()

		self.rect.center=(an,al)
		

		self.speed=[0,0]

		self.VS=1;

		self.jugador=jugador


	#end


	def update(self,evento=None,VS=None,disparo=None):

		
		


		if not self.jugador:

			global goll

			if  not goll:

			


				if balon.rect.center[0]>ANCHO/4:
					self.rect.centery = balon.rect.centery


				
				else:
					self.speed=[0,0]
			else:



				self.speed=[0,0]


				barra2.rect.move_ip(ANCHO -self.rect.center[0]-40 ,ALTO/2-self.rect.center[1])

			




		else:

			if evento:


				if evento.key == K_UP and self.rect.top>0:


					self.speed =[0,-VS]
				elif evento.key == K_DOWN and self.rect.bottom<ALTO:
					self.speed =[0,VS]

				elif evento.key ==K_SPACE:

					if goll:
						goll=false
						
					else:
						#self.speed=[20,0]
						pass

				else:
					self.speed=[0,0]
				
 
			if disparo:
 
				self.speed=[-self.rect.left+20,0]

 

		
		self.rect.move_ip(self.speed)
		
	#end
#class






class Balon(sprite.Sprite):

	def __init__(self):

		sprite.Sprite.__init__(self)

		self.image = image.load("bolita.png")
		self.rect = self.image.get_rect()

		self.rect.center=[ANCHO/2,ALTO/2]



	
		self.velocidad=1




		self.speed=[self.velocidad,self.velocidad]

	#def
	

	def update(self):

		global goll


		if not goll:



			if self.rect.bottom >= ALTO or self.rect.top <= 0:
				
				self.speed[1]=-self.speed[1]
				
			elif self.rect.right >= ANCHO and self.rect.right <= ANCHO+self.velocidad:
				gol[0]+=1
				goll=True


				self.rect.move_ip(ANCHO/2-self.rect.center[0],ALTO/2-self.rect.center[1])




			
				
			

			elif self.rect.left <=0 and self.rect.left >=0-self.velocidad:
				gol[1]+=1
				goll=True



				self.rect.move_ip(ANCHO/2-self.rect.center[0],ALTO/2-self.rect.center[1])




			
			if gol[0]+gol[1]==2:
				print("Juego terminado")
				if gol[0]>gol[1]:
					print("GANASTE !! :)")
				elif gol[0]<gol[1]:
					print("PERDISTE !! :(")
				else:
					print("EMPATE !! :|")

				sys.exit()




			self.rect.move_ip(self.speed)	

		else:


			balon.rect.midleft=barra1.rect.midright



	#end




#class

balon=Balon()
balon2=Balon()

barra1=Barra(40,ALTO/2,true)
barra2=Barra(ANCHO-40,ALTO/2)

key.set_repeat(1)

contador=0
gol=[0,0]
VS=0
speed=1/40






def puntaje():

	fuente=font.SysFont("Consolas",20)
	texto=fuente.render(str(gol[0])+" "+str(gol[1]),false,(255,255,255))
	text_rect=texto.get_rect()
	text_rect.center=[20,ALTO-20]
	
	return texto,text_rect
	

#def


while True:

	reloj.tick(500)




	for evento in event.get():

		if evento.type == QUIT:
			sys.exit()
		elif evento.type == KEYDOWN:

			VS+=speed

			barra1.update(evento,VS)
		
		elif evento.type == KEYUP:
			VS=0
			barra1.update(disparo=evento)
			 


	barra2.update()

	balon.update()
	



	if sprite.collide_rect(balon, barra1) or sprite.collide_rect(balon ,barra2):
		

		balon.speed[0]= -balon.speed[0]






	pantalla.fill(colorFondo)
	texto,rect=puntaje()
	pantalla.blit(barra1.image,barra1.rect)
	pantalla.blit(barra2.image,barra2.rect)
	pantalla.blit(balon.image,balon.rect)

	pantalla.blit(texto,rect)

	display.flip()





#while



