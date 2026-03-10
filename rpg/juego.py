from pygame import *
import sys
import time as Time

import nivel1  




def menuPrincipal():

	ANCHO=640
	ALTO=480


	init()



	pantalla=display.set_mode((ANCHO,ALTO))
	display.set_caption("RPG")

	mixer.music.load("musica/kalimba.mp3")
	mixer.music.play()


	clic= mixer.Sound("musica/disparo.wav")



	reloj = time.Clock()




	#atributos de fondo de pantalla
	rectanguloInicio = Rect(210,244,200,30)
	rectanguloSalir = Rect(210,288,200,30)


	fuenteRPG=font.SysFont("Arial Bold",100)
	fuenteLetras=font.SysFont("Consolas",18)


	RPG= fuenteRPG.render("RPG",True,(0,0,0))

	letraSalir= fuenteLetras.render("Salir",True,(255,255,255))
	letraInicio= fuenteLetras.render("Inicio",True,(0,0,0))


	RPGrect= RPG.get_rect()
	RPGrect.center=(ANCHO/2,ALTO/3)

	letraInicioRect= letraInicio.get_rect()
	letraInicioRect.center=[rectanguloInicio.center[0],rectanguloInicio.center[1]]

	letraSalirRect = letraSalir.get_rect()
	letraSalirRect.center = [rectanguloSalir.center[0],rectanguloSalir.center[1]]
	#end













	while True:


		reloj.tick(30)

		listaeventos=event.get()

		if listaeventos:

			for evento in listaeventos:
				if evento.type == QUIT:
					return
				elif evento.type == MOUSEBUTTONDOWN:

					if evento.button ==1:

						if evento.pos[0]> rectanguloSalir.left and evento.pos[0] < rectanguloSalir.right and evento.pos[1]<rectanguloSalir.bottom and evento.pos[1] > rectanguloSalir.top:
							return

						elif evento.pos[0]> rectanguloInicio.left and evento.pos[0] < rectanguloInicio.right and evento.pos[1]<rectanguloInicio.bottom and evento.pos[1] > rectanguloInicio.top:
							nivel1.nivel1()
							clic.play()
						
							
							
		#if 			

							






		pantalla.fill((0,200,200))
		draw.rect(pantalla,Color(255,255,255,100),rectanguloInicio)
		draw.rect(pantalla,(0,0,0),rectanguloSalir)
		pantalla.blit(RPG,RPGrect)
		pantalla.blit(letraSalir,letraSalirRect)
		pantalla.blit(letraInicio,letraInicioRect)

		display.flip()




	#while




#def





menuPrincipal()




