from database.db import get_connection
from utils.password import verify_password
from utils.jwt import generate_token


def login(email, password):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM t_users
        WHERE email=%s
        AND is_active=1
        """,
        (email,)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()


    if not user:
      return {
          "success": False,
          "message": "Usuario no encontrado"
      }

    if not verify_password(
        password,
        user["password_hash"]
    ):
       return {
        "success": False,
        "message": "Contraseña incorrecta"
       } 

    token = generate_token(user)


    return {
        "success": True,
        "token": token,
        "user": {
            "id": user["id"],
            "name": user["first_name"],
            "role": user["role"]
        }
    }
