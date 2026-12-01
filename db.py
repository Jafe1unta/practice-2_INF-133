import mysql.connector

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="academico"
    )

def listar_carreras():
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT c.*, COUNT(e.id) AS total_estudiantes FROM carreras c LEFT JOIN estudiantes e ON c.id =  e.carrera_id GROUP BY c.id ORDER BY c.id ASC"
        cursor.execute(sql)
        resultado = cursor.fetchall()
        conexion.commit()
        return resultado
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def listar_carrera_id(id):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT * FROM carreras WHERE id = %s"
        cursor.execute(sql, (id,))
        resultado = cursor.fetchone()
        conexion.commit()
        return resultado
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def crear_carrera(nombre, descripcion):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "INSERT INTO carreras (nombre, descripcion) VALUES (%s, %s)"
        cursor.execute(sql, (nombre, descripcion))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def editar_carrera(id, nombre, descripcion):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "UPDATE carreras SET nombre = %s, descripcion = %s WHERE id = %s"
        cursor.execute(sql, (nombre, descripcion, id))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def estudiantes_por_carrera(carrera_id):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "SELECT COUNT(*) FROM estudiantes WHERE carrera_id = %s"
        cursor.execute(sql, (carrera_id, ))
        cantidad = cursor.fetchone()[0]
        conexion.commit()
        return cantidad
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def eliminar_carrera(id):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "DELETE FROM carreras WHERE id = %s"
        cursor.execute(sql, (id,))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def listar_estudiantes():
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT e.*, c.nombre AS carreras FROM estudiantes e JOIN carreras c ON e.carrera_id = c.id"
        cursor.execute(sql)
        conexion.commit()
        return cursor.fetchall()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def listar_estudiante_id(id):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT * FROM estudiantes WHERE id = %s"
        cursor.execute(sql, (id,))
        resultado = cursor.fetchone()
        conexion.commit()
        return resultado
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def crear_estudiante(nombre, apellido, correo, carrera_id):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nombre, apellido, correo, carrera_id))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def editar_estudiante(nombre, apellido, correo, carrera_id, id):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "UPDATE estudiantes SET nombre = %s, apellido = %s, correo = %s, carrera_id = %s WHERE id = %s"
        cursor.execute(sql, (nombre, apellido, correo, carrera_id, id))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def eliminar_estudiante(id):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        sql = "DELETE FROM estudiantes WHERE id = %s"
        cursor.execute(sql, (id,))
        conexion.commit()
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def existe_nombre_carrera(nombre, exclude_id=None):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        if exclude_id is None:
            sql = "SELECT COUNT(*) FROM carreras WHERE nombre = %s"
            cursor.execute(sql, (nombre,))
        else:
            sql = "SELECT COUNT(*) FROM carreras WHERE nombre = %s AND id != %s"
            cursor.execute(sql, (nombre, exclude_id))
        existe = cursor.fetchone()[0]>0
        conexion.commit()
        return existe
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def existe_correo_estudiante(correo, exclude_id=None):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        if exclude_id is None:
            sql = "SELECT COUNT(*) FROM estudiantes WHERE correo = %s"
            cursor.execute(sql, (correo,))
        else:
            sql = "SELECT COUNT(*) FROM estudiantes WHERE correo = %s AND id != %s"
            cursor.execute(sql, (correo, exclude_id))
        existe = cursor.fetchone()[0]>0
        conexion.commit()
        return existe
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def listar_estudiantes_de_carrera(carrera_id):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT * FROM estudiantes WHERE carrera_id = %s ORDER BY apellido ASC, nombre ASC"
        cursor.execute(sql, (carrera_id,))
        resultado = cursor.fetchall()
        conexion.commit()
        return resultado
    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def buscar_estudiantes(busqueda = "", carrera_id = None, pagina = 1, por_pagina = 5):
    conexion = connect()
    cursor = conexion.cursor(dictionary=True)
    try:
        condiciones = []
        parametros = []

        if busqueda:
            condiciones.append("(e.apellido LIKE %s OR e.correo LIKE %s)")
            patron = f"%{busqueda}%"
            parametros.extend([patron, patron])

        if carrera_id:
            condiciones.append("(e.carrera_id = %s)")
            parametros.append(carrera_id)

        where_sql = "WHERE" + "AND".join(condiciones) if condiciones else ""
        offset = (pagina - 1) * por_pagina

        sql = f"SELECT e.*, c.nombre AS carrera From estudiantes e JOIN carreras c ON e.carrera_id = c.id {where_sql} ORDER BY e.id ASC LIMIT %s OFFSET %s"
        parametros.extend([por_pagina, offset])
        cursor.execute(sql, tuple(parametros))
        resultado = cursor.fetchall()
        conexion.commit()
        return resultado

    except Exception as e:
        conexion.rollback()
        raise e
    finally:
        cursor.close()
        conexion.close()

def contar_estudiantes(busqueda = "", carrera_id = None):
    conexion = connect()
    cursor = conexion.cursor()
    try:
        condiciones = []
        parametros = []

        if busqueda:
            condiciones.append("(apellido LIKE %s OR correo LIKE %s)")
            patron = f"%{busqueda}%"
            parametros.extend([patron, patron])

        if carrera_id:
            condiciones.append("(e.carrera_id = %s)")
            parametros.append(carrera_id)

        where_sql = "WHERE" + "AND".join(condiciones) if condiciones else ""
        sql = f"SELECT COUNT(*) FROM estudiantes {where_sql}"

        cursor.execute(sql, tuple(parametros))
        resultado = cursor.fetchone()[0]
        conexion.commit()
        return resultado

    except Exception as e:
        conexion.rollback()
        raise e

    finally:
        cursor.close()
        conexion.close()