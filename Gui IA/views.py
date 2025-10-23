from testefask import app
from flask import render_template
from flask import request, jsonify
import modelo



#rotas


@app.route('/')
@app.route('/GUIIA')
def GUIIA():
    return render_template('chatbot.html')
@app.route('/buscar', methods=['POST'])
def buscar():
    data = request.get_json()
    print(data)
    
    pergunta = data.get('pergunta')
    resposta = modelo.buscar_resposta_semelhante(pergunta)         
    return jsonify({'resposta': resposta})

