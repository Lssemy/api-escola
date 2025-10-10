from flask import Blueprint, request, jsonify
from app.models import db, Aluno

aluno_bp = Blueprint("alunos", __name__)

@aluno_bp.route("/alunos", methods=["GET"])
def listar_alunos():
    alunos = Aluno.query.all()
    return jsonify([{
        "id": a.id, "nome": a.nome, "idade": a.idade, "turma_id": a.turma_id,
        "nota_primeiro_semestre": a.nota_primeiro_semestre,
        "nota_segundo_semestre": a.nota_segundo_semestre,
        "media_final": a.media_final
    } for a in alunos])

@aluno_bp.route("/alunos", methods=["POST"])
def criar_aluno():
    data = request.get_json() or {}
    nota1 = data.get("nota1") or data.get("nota_primeiro_semestre")
    nota2 = data.get("nota2") or data.get("nota_segundo_semestre")
    media = (float(nota1) + float(nota2)) / 2 if nota1 is not None and nota2 is not None else None
    aluno = Aluno(
        nome=data.get("nome"),
        idade=data.get("idade"),
        turma_id=data.get("turma_id"),
        nota_primeiro_semestre=nota1,
        nota_segundo_semestre=nota2,
        media_final=media
    )
    db.session.add(aluno)
    db.session.commit()
    return jsonify({
        "id": aluno.id,
        "nome": aluno.nome,
        "idade": aluno.idade,
        "turma_id": aluno.turma_id,
        "nota_primeiro_semestre": aluno.nota_primeiro_semestre,
        "nota_segundo_semestre": aluno.nota_segundo_semestre,
        "media_final": aluno.media_final
    }), 201

@aluno_bp.route("/alunos/<int:id>", methods=["GET"])
def buscar_aluno(id):
    aluno = Aluno.query.get_or_404(id)
    return jsonify({
        "id": aluno.id,
        "nome": aluno.nome,
        "idade": aluno.idade,
        "turma_id": aluno.turma_id,
        "nota_primeiro_semestre": aluno.nota_primeiro_semestre,
        "nota_segundo_semestre": aluno.nota_segundo_semestre,
        "media_final": aluno.media_final
    })

@aluno_bp.route("/alunos/<int:id>", methods=["PUT"])
def atualizar_aluno(id):
    aluno = Aluno.query.get_or_404(id)
    data = request.get_json() or {}
    if "nome" in data: aluno.nome = data["nome"]
    if "idade" in data: aluno.idade = data["idade"] 
    if "turma_id" in data: aluno.turma_id = data["turma_id"]
    nota1 = data.get("nota1") or data.get("nota_primeiro_semestre") or aluno.nota_primeiro_semestre
    nota2 = data.get("nota2") or data.get("nota_segundo_semestre") or aluno.nota_segundo_semestre
    aluno.nota_primeiro_semestre = nota1
    aluno.nota_segundo_semestre = nota2
    if nota1 is not None and nota2 is not None:
        aluno.media_final = (float(nota1) + float(nota2)) / 2
    db.session.commit()
    return jsonify({
        "id": aluno.id,
        "nome": aluno.nome,
        "idade": aluno.idade,
        "turma_id": aluno.turma_id,
        "nota_primeiro_semestre": aluno.nota_primeiro_semestre,
        "nota_segundo_semestre": aluno.nota_segundo_semestre,
        "media_final": aluno.media_final
    })

@aluno_bp.route("/alunos/<int:id>", methods=["DELETE"])
def deletar_aluno(id):
    aluno = Aluno.query.get_or_404(id)
    db.session.delete(aluno)
    db.session.commit()
    return '', 204