from database.db import get_connection


def get_profile(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            first_name,
            last_name,
            email,
            phone,
            role,
            is_active,
            created_at
        FROM t_users
        WHERE id=%s
        """,
        (user_id,)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if not user:
        return {
            "success": False,
            "message": "Usuario no encontrado"
        }

    return {
        "success": True,
        "user": user
    }
