#tentando implementar clique de mouse
import posix
import OpenGL.GL as gl
import OpenGL.GLUT as glut
import OpenGL.GLU as glu

largura_janela = 0
altura_janela = 0
cliques = 0

def desenhar_eixos():
  gl.glBegin(gl.GL_LINES)
  gl.glColor3f(1, 0, 0, 1)
  gl.glVertex3f(-1, 0, 0)
  gl.glVertex3f(1, 0, 0)
  gl.glEnd()
  gl.glBegin(gl.GL_LINES)
  gl.glColor3f(0, 1, 0, 1)
  gl.glVertex3f(0, -1, 0)
  gl.glVertex3f(0, 1, 0)
  gl.glEnd()

def desenhar_quadrado(r, g, b):
  gl.glBegin(gl.GL_QUADS)
  gl.glColor3f(r, g, b, 1)
  gl.glVertex3f(-0.2, 0.2, 0)
  gl.glVertex3f(0.2, 0.2, 0)
  gl.glVertex3f(0.2, -0.2, 0)
  gl.glVertex3f(-0.2, -0.2, 0)
  gl.glEnd()

def desenhar_quadrado2():
  gl.glBegin(gl.GL_QUADS)
  gl.glColor3f(1, 0, 0, 1)
  gl.glVertex3f(0.6, 0.8, 0)
  gl.glVertex3f(1, 0.8, 0)
  gl.glVertex3f(1, 0.4, 0)
  gl.glVertex3f(0.6, 0.4, 0)
  gl.glEnd()

def desenhar_quadrado3():
  gl.glBegin(gl.GL_QUADS)
  gl.glColor3f(1, 1, 0, 1)
  gl.glVertex3f(-0.4, -0.2, 0)
  gl.glVertex3f(-0.4, -0.6, 0)
  gl.glVertex3f(-0.8, -0.6, 0)
  gl.glVertex3f(-0.8, -0.2, 0)
  gl.glEnd()


def mouse(botao, estado, x, y):
  global cliques
  if botao == glut.GLUT_LEFT_BUTTON and estado == glut.GLUT_DOWN:
    cliques += 1
    print("---------------------------------------------------")
    print(f"altura: {altura_janela}\nlargura: {largura_janela}")
    print("///////////////////////////////////////////////////")
    print(f"X do mouse: {x}\nY do mouse: {y}")
    print(f"resultado da minha conta maluca (y min):{altura_janela-((0.6*altura_janela/2)+altura_janela/2)}")
    print(f"resultado da minha conta maluca (y max):{altura_janela-((0.8*altura_janela/2)+altura_janela/2)}")
    print(f"tentativa {cliques}")
    #Esse if funciona, so tem que ver como ajustar a janela mantendo as proporções certas
    if ((-0.2*largura_janela/2)+(largura_janela/2))<x<((0.2*largura_janela/2)+(largura_janela/2)) and altura_janela-((0.2*altura_janela/2)+altura_janela/2) <y< altura_janela-((-0.2*altura_janela/2)+altura_janela/2):
      print("deu certo?")
      gl.glClearColor(1, 1, 1, 1)
      
    elif ((0.6*largura_janela/2)+(largura_janela/2))<x<((1*largura_janela/2)+(largura_janela/2)) and altura_janela-((0.8*altura_janela/2)+altura_janela/2) <y< altura_janela-((0.4*altura_janela/2)+altura_janela/2):
      gl.glClearColor(1, 0, 1, 1)
      print("apertou o vermelho")

    elif ((-0.8*largura_janela/2)+(largura_janela/2))<x<((-0.4*largura_janela/2)+(largura_janela/2)) and altura_janela-((-0.2*altura_janela/2)+altura_janela/2) <y< altura_janela-((-0.6*altura_janela/2)+altura_janela/2):
      gl.glClearColor(1, 0.5, 1, 0.7)
      print("apertou o amarelo")
    
  else:
    gl.glClearColor(0, 0, 0, 0)
    
  gl.glClear(gl.GL_COLOR_BUFFER_BIT)
  desenhar_quadrado(0, 1, 0)
  desenhar_quadrado2()
  desenhar_quadrado3()
  desenhar_eixos()
  glut.glutSwapBuffers()

def resize(largura, altura):
  global altura_janela
  global largura_janela
  altura_janela = altura
  largura_janela = largura
  gl.glViewport(0, 0, altura, largura)
  
def display():
  gl.glClear(gl.GL_COLOR_BUFFER_BIT)
  gl.glShadeModel(gl.GL_FLAT)
  desenhar_quadrado(0, 1, 0)
  desenhar_quadrado2()
  desenhar_quadrado3()
  desenhar_eixos()
  glut.glutSwapBuffers()


glut.glutInit()
glut.glutInitDisplayMode(0)
glut.glutCreateWindow('Gustavo Rodrigues Viana')
glut.glutReshapeWindow(512, 512)
glut.glutDisplayFunc(display)
glut.glutReshapeFunc(resize)
glut.glutMouseFunc(mouse)
glut.glutMainLoop()


#explicação do if que funcionou:
#(([menor valor de x do objeto]*largura_janela/2)+(largura_janela/2))<x<(([maior valor de x do objeto]*largura_janela/2)+(largura_janela/2)) and altura_janela-(([maior valor de y do objeto]*altura_janela/2)+altura_janela/2) <y< altura_janela-(([menor valor de y do objeto]*altura_janela/2)+altura_janela/2)
#OBS: essa conta provavelmente não funciona muito bem com formas que não sejam quadrados (vai ter como clicar em espaços vazios e ainda assim ativar a ação do objeto e coisas do gênero)