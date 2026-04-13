import os

def logic_bomb():
    if not os.path.exists('Usuario_activo.txt'):
        print('usuario eliminado')

        with open ('alerta.txt', 'w') as f:
            f.write ('you have been bombed') 

        else:
            print('sigo contratado :)')

logic_bomb()
