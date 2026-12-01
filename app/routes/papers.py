# Method URL	            Fungsi
# POST	 /papers	        Upload paper (file PDF + judul dalam satu request)
# GET	 /papers/<id>/file	Download atau buka PDF-nya
# DELETE /papers/<id>	    Hapus paper dan file PDF-nya dari folder

# import first
import os, uuid
from flask import request, jsonify, current_app, send_from_directory, Blueprint, send_file
from werkzeug.utils import secure_filename
from sqlalchemy.orm import Session
from sqlalchemy import select
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import db, Paper
from app import UPLOAD_FOLDER


paper_bp = Blueprint("paper", __name__)
@paper_bp.route("/papers", methods=["POST"])
@jwt_required()
def create_paper():
    
    current_user_id = get_jwt_identity()    
    file = request.files.get("file")
    if not file or file.filename == "":
        return jsonify(error="file is required"), 400
    if not file.filename.lower().endswith(".pdf"):
        return jsonify(error="only PDF files are allowed"), 400

    # cek isi file benar-benar PDF (PDF selalu diawali "%PDF-")
    if file.read(5) != b"%PDF-":
        return jsonify(error="file is not a valid PDF"), 400
    file.seek(0)  # kembalikan posisi baca ke awal sebelum disimpan

    original = secure_filename(file.filename)       # bersihkan nama file berbahaya
    stored = f"{uuid.uuid4().hex}.pdf"              # nama acak, anti bentrok
    # file.save(os.path.join(current_app.config["UPLOAD_FOLDER"], stored))
    file.save(os.path.join(UPLOAD_FOLDER, stored))


    with Session(bind=db.engine) as session_yeah:
        paper = Paper(stored_title=stored, original_title=original, user_id = current_user_id)
        session_yeah.add(paper)
        session_yeah.commit()
        
        return jsonify(
            paper.paper_info() ), 201


@paper_bp.route("/papers/<int:paper_id>/file", methods=["GET"])
@jwt_required()
def download_file(paper_id):
    with Session(bind=db.engine) as session:
        paper = session.scalars(select(Paper).where(Paper.id == paper_id)).first()
        if not paper:
            return jsonify({
                "status": 400,
                "message": "No paper with this ID"
            }), 400
        file_path = os.path.join(UPLOAD_FOLDER,paper.user_id,paper.stored_title)
        return send_file(
            file_path, 
            as_attachment = True,
            download_name=paper.original_title,
            mimetype="application/pdf"
            )


@paper_bp.route("/papers/<int:paper_id>/file", methods=["DELETE"])
@jwt_required()
def delete_file(paper_id):
    with Session(bind=db.engine) as session:
        paper = session.scalars(select(Paper).where(Paper.id == paper_id)).first()
        if not paper:
            return jsonify({
                "status": 400,
                "message": "No paper with this ID"
            }), 400
        session.delete(paper)
        session.commit()
        return jsonify({"message": "Paper deleted successfully", "status": 200}), 200

# Imrprove fitures:
#  - bagaimana caranya supaya si paper waktu donwload akan masuk ke google drive dna bisa download file dari google drive