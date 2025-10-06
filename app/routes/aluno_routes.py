from flask import Blueprint, request, jsonify
from app.models import db, Aluno

aluno_bp = Blueprint("alunos", __name__)

@aluno_bp.route("/", methods=["GET"])
def listar_alunos():
    alunos = Aluno.query.all()
    return jsonify([{
        "id": a.id, "nome": a.nome, "idade": a.idade, "turma_id": a.turma_id,
        "nota1": a.nota_primeiro_semestre, "nota2": a.nota_segundo_semestre, "media": a.media_final
    } for a in alunos])


@aluno_bp.route("/", methods=["POST"])
def criar_aluno():
    data = request.get_json()
    aluno = Aluno(
        nome=data["nome"], idade=data["idade"], turma_id=data["turma_id"],
        nota_primeiro_semestre=data.get("nota1"), nota_segundo_semestre=data.get("nota2")
    )
    db.session.add(aluno)
    db.session.commit()
    return jsonify({"msg": "Aluno criado", "id": aluno.id}), 201


@aluno_bp.route("/<int:id>", methods=["GET"])
def buscar_aluno(id):
    aluno = Aluno.query.get_or_404(id)
    return jsonify({
        "id": aluno.id, "nome": aluno.nome, "idade": aluno.idade, "turma_id": aluno.turma_id,
        "nota1": aluno.nota_primeiro_semestre, "nota2": aluno.nota_segundo_semestre, "media": aluno.media_final
    })

@aluno_bp.route("/<int:id>", methods=["PUT"])
def atualizar_aluno(id):
    aluno = Aluno.query.get_or_404(id)
    data = request.get_json()
    if "nome" in data: aluno.nome = data["nome"]
    if "idade" in data: aluno.idade = data["idade"] 
    if "turma_id" in data: aluno.turma_id = data["turma_id"]
    if "nota1" in data: aluno.nota_primeiro_semestre = data["nota1"]
    if "nota2" in data: aluno.nota_segundo_semestre = data["nota2"]
    db.session.commit()
    return jsonify({"msg": "Aluno atualizado"})

@aluno_bp.route("/<int:id>", methods=["DELETE"])
def deletar_aluno(id):
    aluno = Aluno.query.get_or_404(id)
    db.session.delete(aluno)
    db.session.commit()
    return jsonify({"msg": "Aluno deletado"})