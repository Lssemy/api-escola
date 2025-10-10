from flask import Flask, jsonify, send_from_directory, request
import logging
from flask_swagger_ui import get_swaggerui_blueprint
from flask_cors import CORS
from app.models import db, Professor, Turma, Aluno
from app.routes.professor_routes import professor_bp
from app.routes.turma_routes import turma_bp
from app.routes.aluno_routes import aluno_bp

logging.basicConfig(level=logging.INFO)

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'

db.init_app(app)

with app.app_context():
    db.create_all()
    print("✅ TABELAS CRIADAS COM SUCESSO!")

SWAGGER_URL = '/api/docs'
API_URL = '/static/swagger.json'

swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={'app_name': "API Escola"}
)

# registre com prefixo central '/api' — evita duplicar '/turmas', '/professores', '/alunos'
app.register_blueprint(professor_bp, url_prefix='/api')
app.register_blueprint(turma_bp, url_prefix='/api')
app.register_blueprint(aluno_bp, url_prefix='/api')
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

@app.route("/")
def home():
    return jsonify({"msg": "API funcionando"})

@app.before_request
def log_request():
    app.logger.info("Incoming: %s %s", request.method, request.path)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')