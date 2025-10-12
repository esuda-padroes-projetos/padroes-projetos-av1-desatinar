import sqlite3
import os
import requests
import random
from dotenv import load_dotenv
load_dotenv()

CAMINHO_DB = '../database/avatares.db'
DIR_IMAGEM = os.path.join(os.path.dirname(__file__), 'static/imagens')
os.makedirs(DIR_IMAGEM, exist_ok=True)

CHAVE_API_HUGGING_FACE = os.getenv('CHAVE_API_HUGGING_FACE')

if not CHAVE_API_HUGGING_FACE:
    raise ValueError('Chave da API não encontrada')

MODELO_ID = 'stabilityai/stable-diffusion-xl-base-1.0'
URL_API = f'https://api-inference.huggingface.co/models/{MODELO_ID}'

class AvatarFachada:
    def _get_conexao_db(self):
        conexao = sqlite3.connect(CAMINHO_DB)
        conexao.row_factory = sqlite3.Row
        return conexao
    
    def _gerar_prompt_pixelado(self, entrada_usuario: str) -> str:
        '''Cria um prompt aprimorado com variações de estilo.'''

        estilos = [
            "retro fantasy style",
            "cyberpunk neon lights",
            "cozy village style like Stardew Valley",
            "forest adventure theme",
            "space sci-fi theme",
            "modern city pop aesthetic",
            "beach summer vibes",
            "classic RPG pixel world"
        ]

        poses = [
            "smiling happily",
            "in battle stance",
            "holding a tiny weapon",
            "cute idle pose",
            "standing with confidence",
            "waving hand",
            "floating slightly"
        ]

        paletas = [
            "pastel and bright colors",
            "vibrant 32-color palette",
            "soft retro tones",
            "saturated candy palette",
            "warm pink and blue hues"
        ]

        estilo = random.choice(estilos)
        pose = random.choice(poses)
        paleta = random.choice(paletas)

        prompt_final = (
            f"cute pixel art avatar of {entrada_usuario}, {estilo}, {pose}, "
            f"in 16-bit retro game style, 64x64 resolution, {paleta}, "
            "chibi proportions (large head, big sparkling eyes, small body), "
            "soft blocky shading with light dithering, "
            "simple centered background resembling classic pixel games, "
            "inspired by Kirby, Stardew Valley, and Celeste, digital art"
        )

        print(f"Prompt gerado: {prompt_final}")
        return prompt_final

    def _gerar_pixel_art(self, prompt_usuario: str):
        '''Chama a API do Hugging Face para gerar a imagem pixelada.'''
        prompt_final = self._gerar_prompt_pixelado(prompt_usuario)

        headers = {"Authorization": f"Bearer {CHAVE_API_HUGGING_FACE}"}
        payload = {"inputs": prompt_final}

        print(f'Enviando prompt para o Hugging Face')
        response = requests.post(URL_API, headers=headers, json=payload)

        if response.status_code == 200:
            return response.content
        else:
            try:
                erro = response.json().get('error', 'Erro desconhecido')
            except Exception:
                erro = response.text
            print(f'Erro da API Hugging Face: {erro}')
            raise Exception(f"Erro da API: {erro}")

    def listar_avatares(self):
        conexao = self._get_conexao_db()
        avatares = conexao.execute('SELECT * FROM avatares ORDER BY id DESC').fetchall()
        conexao.close()
        lista = []
        for a in avatares:
            d = dict(a)
            d['url_imagem'] = d.get('caminho_imagem', None)
            lista.append(d)
        return lista
    
    def criar_avatar(self, prompt: str):
        '''Cria um novo avatar com base em um prompt e salva no banco'''
        try:
            imagem_bytes = self._gerar_pixel_art(prompt)

            nome_arquivo = f'avatar_{os.urandom(8).hex()}.png'
            caminho_completo = os.path.join(DIR_IMAGEM, nome_arquivo)

            with open(caminho_completo, 'wb') as arquivo:
                arquivo.write(imagem_bytes)
            
            caminho_relativo = f'static/imagens/{nome_arquivo}'

            conexao = self._get_conexao_db()
            conexao.execute(
                'INSERT INTO avatares (prompt, caminho_imagem) VALUES (?, ?)',
                (prompt, caminho_relativo)
            )

            conexao.commit()
            conexao.close()

            return {
                "success": True,
                "message": "Avatar criado com sucesso!",
                "url_imagem": caminho_relativo
            }
        except Exception as e:
            return {"success": False, "message": str(e)}

    def editar_avatar(self, id_avatar: int, novo_prompt: str):
        '''Edita o prompt e cria uma nova imagem correspondente'''
        try:
            conexao = self._get_conexao_db()
            avatar = conexao.execute(
                'SELECT caminho_imagem FROM avatares WHERE id = ?', (id_avatar,)
            ).fetchone()

            if not avatar:
                conexao.close()
                return {"success": False, "message": "Avatar não encontrado."}
            
            caminho_antigo = os.path.join(os.path.dirname(__file__), avatar['caminho_imagem'])
            if os.path.exists(caminho_antigo):
                os.remove(caminho_antigo)

            imagem_bytes = self._gerar_pixel_art(novo_prompt)
            
            nome_arquivo = f"avatar_{os.urandom(8).hex()}.png"
            caminho_completo = os.path.join(DIR_IMAGEM, nome_arquivo)

            with open(caminho_completo, 'wb') as arquivo:
                arquivo.write(imagem_bytes)

            caminho_relativo = f"static/imagens/{nome_arquivo}"

            conexao.execute(
                'UPDATE avatares SET prompt = ?, caminho_imagem = ? WHERE id = ?',
                (novo_prompt, caminho_relativo, id_avatar)
            )
            conexao.commit()
            conexao.close()

            return {"success": True, "message": "Avatar atualizado com sucesso!"}
        
        except Exception as e:
            return {"success": False, "message": str(e)}

    def deletar_avatar(self, id_avatar: int):
        '''Remove um avatar e sua imagem do sistema'''
        conexao = self._get_conexao_db()
        avatar = conexao.execute(
            'SELECT caminho_imagem FROM avatares WHERE id = ?', (id_avatar,)
            ).fetchone()
        
        if avatar:
            conexao.execute('DELETE FROM avatares WHERE id = ?', (id_avatar,))
            conexao.commit()

            caminho_completo = os.path.join(os.path.dirname(__file__), avatar['caminho_imagem'])
            if os.path.exists(caminho_completo):
                os.remove(caminho_completo)

            conexao.close()
            return {"success": True, "message": "Avatar deletado com sucesso."}
        
        conexao.close()
        return {"success": False, "message": "Avatar não encontrado."}