import os
import shutil

# Use o caminho da pasta Temp com o nome do usuário atual
import getpass
usuario = getpass.getuser()
pasta_temp = f'C:\\Users\\{usuario}\\AppData\\Local\\Temp'

# Percorre todos os itens dentro da pasta Temp
for item in os.listdir(pasta_temp):
    caminho_item = os.path.join(pasta_temp, item)
    
    try:
        if os.path.isfile(caminho_item) or os.path.islink(caminho_item):
            os.remove(caminho_item)
        elif os.path.isdir(caminho_item):
            shutil.rmtree(caminho_item)
    except Exception as e:
        print(f"Não foi possível remover {caminho_item}: {e}")
