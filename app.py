from fastapi import FastAPI, HTTPException, status
from database import Autor, Libro, Editorial, db_session
from schema import (
    CreacionAutor,
    CreacionLibro,
    CreacionEditorial,
    RespuestaAutor,
    RespuestaLibro,
    RespuestaEditorial,
)


app = FastAPI()


@app.middleware("http")
def cerrar_sesion_bd(request, call_next):
    try:
        return call_next(request)
    finally:
        db_session.remove()


@app.get("/autores", response_model=list[RespuestaAutor])
def obtener_autores():
    try:
        return Autor.query.all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener los autores: {e}",
        )

#T1-1-1
@app.get("/autores/{autor_id}", response_model=RespuestaAutor)
def obtener_autor(autor_id: int):
    try:
        autor = Autor.query.get(autor_id)

        if not autor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Autor no encontrado",
            )

        return autor
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener el autor: {e}",
        )

#T1-1-2
@app.put("/autores/{autor_id}", response_model=RespuestaAutor)
def actualizar_autor(autor_id: int, autor_data: CreacionAutor):
    try:
        autor = Autor.query.get(autor_id)

        if not autor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Autor no encontrado",
            )

        autor.nombre = autor_data.nombre
        autor.nacionalidad = autor_data.nacionalidad
        autor.email = autor_data.email

        db_session.commit()
        db_session.refresh(autor)

        return autor
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al actualizar el autor: {e}",
        )

#T1-1-3
@app.delete("/autores/{autor_id}")
def eliminar_autor(autor_id: int):
    try:
        autor = Autor.query.get(autor_id)

        if not autor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Autor no encontrado",
            )

        db_session.delete(autor)
        db_session.commit()

        return {"mensaje": "Autor eliminado"}
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al eliminar el autor: {e}",
        )

@app.post(
    "/autores",
    status_code=status.HTTP_201_CREATED,
    response_model=RespuestaAutor,
)
def crear_autor(autor_data: CreacionAutor):
    try:
        autor = Autor(
            nombre=autor_data.nombre,
            nacionalidad=autor_data.nacionalidad,
            email=autor_data.email
        )

        db_session.add(autor)
        db_session.commit()
        db_session.refresh(autor)

        return autor
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar crear el autor: {e}",
        )


@app.get("/libros", response_model=list[RespuestaLibro])
def obtener_libros():
    try:
        return Libro.query.all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener los libros: {e}",
        )


@app.get("/libros/{libro_id}", response_model=RespuestaLibro)
def obtener_libro(libro_id: int):
    try:
        libro = Libro.query.get(libro_id)

        if not libro:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Libro no encontrado",
            )

        return libro
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener el libro con ID {libro_id}: {e}",
        )


@app.post("/libros", status_code=status.HTTP_201_CREATED, response_model=RespuestaLibro)
def crear_libro(libro_data: CreacionLibro):
    try:
        autor = Autor.query.get(libro_data.autor_id)

        if not autor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="El autor no existe",
            )
            
        editorial = Editorial.query.get(libro_data.editorial_id)

        if not editorial:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="La editorial no existe",
        )
        
        libro = Libro(
            titulo=libro_data.titulo,
            anio_edicion=libro_data.anio_edicion,
            precio=libro_data.precio,
            autor_id=libro_data.autor_id,
            editorial_id=libro_data.editorial_id
        )

        db_session.add(libro)
        db_session.commit()
        db_session.refresh(libro)

        return libro
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar crear el libro: {e}",
        )



@app.put("/libros/{libro_id}", response_model=RespuestaLibro)
def actualizar_libro(libro_id: int, libro_data: CreacionLibro):
    try:
        libro = Libro.query.get(libro_id)

        if not libro:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Libro no encontrado",
            )

        autor = Autor.query.get(libro_data.autor_id)

        if not autor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="El autor no existe",
            )
            
        editorial = Editorial.query.get(libro_data.editorial_id)

        if not editorial:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="La editorial no existe",
            )

        libro.titulo = libro_data.titulo
        libro.anio_edicion = libro_data.anio_edicion
        libro.precio = libro_data.precio
        libro.autor_id = libro_data.autor_id
        libro.editorial_id = libro_data.editorial_id

        db_session.commit()
        db_session.refresh(libro)

        return libro
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar actualizar el libro con ID {libro_id}: {e}",
        )


@app.delete("/libros/{libro_id}")
def eliminar_libro(libro_id: int):
    try:
        libro = Libro.query.get(libro_id)

        if not libro:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Libro no encontrado",
            )

        db_session.delete(libro)
        db_session.commit()

        return {"mensaje": "Libro eliminado"}
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar eliminar el libro con ID {libro_id}: {e}",
        )


#T1-2-1
@app.get("/editoriales", response_model=list[RespuestaEditorial])
def obtener_editoriales():
    try:
        return Editorial.query.all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener las editoriales: {e}",
        )

#T1-2-2
@app.get("/editoriales/{editorial_id}", response_model=RespuestaEditorial)
def obtener_editorial(editorial_id: int):
    try:
        editorial = Editorial.query.get(editorial_id)

        if not editorial:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Editorial no encontrada",
            )

        return editorial
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener la editorial: {e}",
        )

#T1-2-3
@app.post(
    "/editoriales",
    status_code=status.HTTP_201_CREATED,
    response_model=RespuestaEditorial,
)
def crear_editorial(editorial_data: CreacionEditorial):
    try:
        editorial = Editorial(
            nombre=editorial_data.nombre,
            pais=editorial_data.pais
        )

        db_session.add(editorial)
        db_session.commit()
        db_session.refresh(editorial)

        return editorial
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al crear la editorial: {e}",
        )
