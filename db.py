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
        sql = "SELECT * FROM carreras"
        cursor.execute(sql)
        conexion.commit()
        return cursor.fetchall()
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
        conexion.commit()
        return cursor.fetchone()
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
    cursor = conexion.cursor()
    try:
        sql = "SELECT * FROM estudiantes WHERE id = %s"
        cursor.execute(sql, (id,))
        conexion.commit()
        return cursor.fetchone()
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