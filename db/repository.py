from db.database import get_connection
from core.models import Document

class DocumentRepository:

    def add_document(self, doc : Document):
        conn = get_connection()
        cursor = conn.cursor()

        # cursor.execute("""
        #     INSERT INTO documents (
        #     name, path, thumbnail_path, tags, 
        #     description, upload_date, lecture_date, 
        #     total_pages
        #     )
        #     VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        #     """, (
        #         db_values[0],db_values[1], db_values[2],
        #         db_values[3],db_values[4], db_values[5],
        #         db_values[6],db_values[7]
        #     ))

        cursor.execute("""
                    INSERT INTO documents (
                    name, path, thumbnail_path, tags, 
                    description, upload_date, lecture_date, 
                    total_pages
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,(
                        doc.name,
                        doc.path,
                        doc.thumbnail_path,
                        doc.tags,
                        doc.description,
                        doc.upload_date,
                        doc.lecture_date,
                        doc.total_pages 
                    ))

        conn.commit()
        conn.close()

    def search_documents(self, tag=None, date=None):
            conn = get_connection()
            cursor = conn.cursor()

            query = "SELECT * FROM documents"
            conditions = []
            params = []

            # WHERE, OR

            if tag:
                for t in tag.split(","):
                    t = t.strip()
                    if t:
                        conditions.append("LOWER(tags) LIKE LOWER(?)")
                        params.append(f"%{t}%")

            if date:
                conditions.append("lecture_date = ?")
                params.append(date)

            if conditions:
                 # query
                 # WHERE
                 # tags LIKE ?
                 # lecture_date = ?
                 # tags LIKE ? OR lecture_date = ?
                 
                 query += " WHERE " + " OR ".join(conditions)

            cursor.execute(query, params)
            rows = cursor.fetchall()
            conn.close()

            return [Document(*row) for row in rows]