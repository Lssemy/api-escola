from flask import Blueprint, request, jsonify
from app import db
from app.models import Turma, Professor

turma_bp = Blueprint("turma", __name__, url_prefix="/turmas")


@turma_bp.route("/", methods=["POST"])
def criar_turma():
    data = request.get_json()
    nova_turma = Turma(
        nome=data.get("nome"),
        periodo=data.get("periodo"),
        professor_id=data.get("professor_id")
    )
    db.session.add(nova_turma)
    db.session.commit()
    return jsonify({"mensagem": "Turma criada com sucesso!", "turma": {
        "id": nova_turma.id,
        "nome": nova_turma.nome,
        "periodo": nova_turma.periodo,
        "professor_id": nova_turma.professor_id
    }}), 201


@turma_bp.route("/", methods=["GET"])
def listar_turmas():
    turmas = Turma.query.all()
    resultado = []
    for t in turmas:
        resultado.append({
            "id": t.id,
            "nome": t.nome,
            "periodo": t.periodo,
            "professor_id": t.professor_id
        })
    return jsonify(resultado), 200


@turma_bp.route("/<int:id>", methods=["GET"])
def buscar_turma(id):
    turma = Turma.query.get_or_404(id)
    return jsonify({
        "id": turma.id,
        "nome": turma.nome,
        "periodo": turma.periodo,
        "professor_id": turma.professor_id
    }), 200

@turma_bp.route("/<int:id>", methods=["PUT"])
def atualizar_turma(id):
    turma = Turma.query.get_or_404(id)
    data = request.get_json()
    turma.nome = data.get("nome", turma.nome)
    turma.periodo = data.get("periodo", turma.periodo)
    turma.professor_id = data.get("professor_id", turma.professor_id)
    db.session.commit()
    return jsonify({"mensagem": "Turma atualizada!", "turma": {
        "id": turma.id,
        "nome": turma.nome,
        "periodo": turma.periodo,
        "professor_id": turma.professor_id
    }}), 200


@turma_bp.route("/<int:id>", methods=["DELETE"])
def deletar_turma(id):
    turma = Turma.query.get_or_404(id)
    db.session.delete(turma)
    db.session.commit()
    return jsonify({"mensagem": "Turma deletada!"}), 200
