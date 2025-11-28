import PySimpleGUI as sg
from db import *

sg.theme('LightBlue2')

def actualizar_tabla_usuarios(window):
    usuarios = get_users()
    window['-TAB_USUARIOS-'].update(values=[[u['id_usuario'], u['nombre'], u['correo']] for u in usuarios])

def actualizar_tabla_categorias(window):
    categorias = get_categorias()
    window['-TAB_CATEGORIAS-'].update(values=[[c['id_categoria'], c['nombre_categoria'], c['descripcion']] for c in categorias])

def actualizar_tabla_articulos(window):
    articulos = get_articulos()
    data = []
    for a in articulos:
        data.append([
            a['id_articulo'], 
            a['nombre'], 
            a['descripcion'], 
            f"${a['precio_inicial']:,}",
            a['precio_inicial'], 
            a['id_usuario'], 
            a['id_categoria']
        ])
    window['-TAB_ARTICULOS-'].update(values=data)

def actualizar_tabla_ofertas(window):
    ofertas = get_ofertas()
    window['-TAB_OFERTAS-'].update(values=[[o['id_oferta'], o['id_articulo'], o['id_usuario'], f"${o['monto']:,}", o['fecha_oferta']] for o in ofertas])

def actualizar_tabla_comentarios(window):
    comentarios = get_comentarios()
    window['-TAB_COMENTARIOS-'].update(values=[[c['id_comentario'], c['emisor'], c['receptor'], c['contenido'], c['calificacion']] for c in comentarios])

def actualizar_tabla_historial(window):
    historial = get_historial()
    window['-TAB_HISTORIAL-'].update(
        values=[[h['id_historial'], h['id_articulo'], h['id_comprador'], h['id_vendedor'], f"${h['precio_final']:,}", h['fecha_venta']] for h in historial]
    )

# --- Definición de Pestañas

# Pestaña 1: Usuarios
tab_usuarios = [
    [sg.Text('Nombre'), sg.Input(key='u_nombre')],
    [sg.Text('Correo'), sg.Input(key='u_correo')],
    [sg.Text('Password'), sg.Input(key='u_password', password_char='*')],
    [sg.Button('Insertar Usuario')],
    [sg.Table(values=[], headings=['ID', 'Nombre', 'Correo'], key='-TAB_USUARIOS-', 
              auto_size_columns=False, col_widths=[5, 20, 25], justification='left')]
]

# Pestaña 2: Categorías
tab_categorias = [
    [sg.Text('Nombre'), sg.Input(key='c_nombre')],
    [sg.Text('Descripción'), sg.Input(key='c_descripcion')],
    [sg.Button('Insertar Categoria')],
    [sg.Table(values=[], headings=['ID', 'Nombre', 'Descripción'], key='-TAB_CATEGORIAS-', auto_size_columns=False, col_widths=[5, 20, 30])]
]

# Pestaña 3: Artículos 

tab_articulos = [
    [sg.Text('ID Seleccionado:'), sg.Input(key='a_id', readonly=True, size=(5,1)), sg.Text('(Solo lectura)')],
    [sg.Text('Nombre'), sg.Input(key='a_nombre')],
    [sg.Text('Descripción'), sg.Input(key='a_descripcion')],
    [sg.Text('Precio ($)'), sg.Input(key='a_precio')],
    [sg.Text('Usuario'), sg.Combo([], key='a_usuario', size=(20,1))],
    [sg.Text('Categoría'), sg.Combo([], key='a_categoria', size=(20,1))],
    
    [sg.Button('Crear Articulo', button_color=('white', 'green')), 
     sg.Button('Actualizar Articulo', button_color=('white', 'blue')), 
     sg.Button('Eliminar Articulo', button_color=('white', 'red')),
     sg.Button('Limpiar Campos')],
    [sg.Text('Haz clic en una fila para seleccionar un artículo para editar o borrar:')],
   
    [sg.Table(values=[], 
              headings=['ID', 'Nombre', 'Descripción', 'Precio ($)', 'PrecioRaw', 'Dueño', 'Cat'], 
              visible_column_map=[True, True, True, True, False, True, True],
              key='-TAB_ARTICULOS-', enable_events=True, select_mode=sg.TABLE_SELECT_MODE_BROWSE,
              auto_size_columns=False, col_widths=[5, 15, 25, 12, 0, 5, 5])]
]

# Pestaña 4: Ofertas
tab_ofertas = [
    [sg.Text('Articulo ID'), sg.Input(key='of_articulo')],
    [sg.Text('Usuario ID'), sg.Input(key='of_usuario')],
    [sg.Text('Monto ($)'), sg.Input(key='of_monto')],
    [sg.Button('Insertar Oferta')],
    [sg.Table(values=[], headings=['ID', 'Articulo', 'Usuario', 'Monto', 'Fecha'], key='-TAB_OFERTAS-', auto_size_columns=False)]
]

# Pestaña 5: Comentarios
tab_comentarios = [
    [sg.Text('Emisor ID'), sg.Input(key='cm_emisor')],
    [sg.Text('Receptor ID'), sg.Input(key='cm_receptor')],
    [sg.Text('Contenido'), sg.Input(key='cm_contenido')],
    [sg.Text('Calificación (1-5)'), sg.Input(key='cm_calificacion')],
    [sg.Button('Insertar Comentario')],
    [sg.Table(values=[], headings=['ID', 'Emisor', 'Receptor', 'Contenido', 'Calif.'], key='-TAB_COMENTARIOS-', auto_size_columns=False)]
]

# Pestaña 6: Historial
tab_historial = [
    [sg.Text('Historial de Ventas Realizadas', font=('Helvetica', 12, 'bold'))],
    [sg.Table(values=[], 
              headings=['ID Venta', 'ID Art.', 'ID Comprador', 'ID Vendedor', 'Precio Final', 'Fecha'], 
              key='-TAB_HISTORIAL-', 
              auto_size_columns=False, 
              col_widths=[8, 8, 12, 12, 15, 20],
              justification='center')]
]

# Layout Principal
layout = [
    [sg.Text('Gestión de Marketplace (Admin)', font=('Helvetica', 16))],
    [sg.TabGroup([[sg.Tab('Usuarios', tab_usuarios),
                   sg.Tab('Categorias', tab_categorias),
                   sg.Tab('Articulos', tab_articulos),
                   sg.Tab('Ofertas', tab_ofertas),
                   sg.Tab('Comentarios', tab_comentarios),
                   sg.Tab('Historial', tab_historial)]])]
]

window = sg.Window('Marketplace - Proyecto Final', layout, finalize=True)

# --- 
def actualizar_combos():
    try:
        usuarios = get_users()
        categorias = get_categorias()
        window['a_usuario'].update([u['nombre'] for u in usuarios])
        window['a_categoria'].update([c['nombre_categoria'] for c in categorias])
    except Exception as e:
        print(f"Error cargando combos: {e}")

actualizar_combos()
actualizar_tabla_usuarios(window)
actualizar_tabla_categorias(window)
actualizar_tabla_articulos(window)
actualizar_tabla_ofertas(window)
actualizar_tabla_comentarios(window)
actualizar_tabla_historial(window)

# --- Loop Principal de Eventos ---
while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSED:
        break

    # EVENTOS USUARIOS
    if event == 'Insertar Usuario':
        if values['u_nombre'] and values['u_correo']:
            insert_user(values['u_nombre'], values['u_correo'], values['u_password'])
            actualizar_tabla_usuarios(window)
            actualizar_combos() 
            sg.popup('Usuario creado correctamente.')
        else:
            sg.popup_error('Faltan datos obligatorios.')

    # EVENTOS CATEGORIAS 
    if event == 'Insertar Categoria':
        if values['c_nombre']:
            insert_categoria(values['c_nombre'], values['c_descripcion'])
            actualizar_tabla_categorias(window)
            actualizar_combos()
            sg.popup('Categoría creada correctamente.')

    # EVENTOS ARTÍCULOS
    
    # 1. Selección de fila para Editar/Borrar
    if event == '-TAB_ARTICULOS-':
        try:
            seleccion = values['-TAB_ARTICULOS-']
            if seleccion:
                index = seleccion[0] if isinstance(seleccion, list) else seleccion
                # Obtenemos los datos de la fila seleccionada
                row_data = window['-TAB_ARTICULOS-'].get()[index]
                
                # Llenamos los inputs
                window['a_id'].update(row_data[0])
                window['a_nombre'].update(row_data[1])
                window['a_descripcion'].update(row_data[2])
                window['a_precio'].update(row_data[4]) 
        except Exception as e:
            print(f"Error al seleccionar: {e}")

    # 2. Insert
    if event == 'Crear Articulo':
        try:
            precio = int(values['a_precio'])
            usuarios_list = get_users()
            categorias_list = get_categorias()
            id_usuario = next(u['id_usuario'] for u in usuarios_list if u['nombre'] == values['a_usuario'])
            id_categoria = next(c['id_categoria'] for c in categorias_list if c['nombre_categoria'] == values['a_categoria'])
            
            insert_articulo(values['a_nombre'], values['a_descripcion'], precio, id_usuario, id_categoria)
            actualizar_tabla_articulos(window)
            sg.popup("Artículo publicado exitosamente.")
        except ValueError:
            sg.popup_error("El precio debe ser un número entero.")
        except StopIteration:
            sg.popup_error("Selecciona un Usuario y una Categoría válidos.")
        except Exception as e:
            sg.popup_error(f"Error: {e}")

    # 3. Update
    if event == 'Actualizar Articulo':
        try:
            id_art = values['a_id']
            if not id_art:
                sg.popup_error("Selecciona un artículo de la tabla primero.")
                continue
            
            precio = int(values['a_precio'])
            update_articulo(id_art, values['a_nombre'], values['a_descripcion'], precio)
            actualizar_tabla_articulos(window)
            sg.popup("Artículo actualizado.")
        except Exception as e:
            sg.popup_error(f"Error al actualizar: {e}")

    # 4. Delete
    if event == 'Eliminar Articulo':
        try:
            id_art = values['a_id']
            if not id_art:
                sg.popup_error("Selecciona un artículo de la tabla primero.")
                continue
            
            confirm = sg.popup_yes_no(f"¿Estás seguro de eliminar el artículo ID {id_art}?\nSe borrarán también sus ofertas.")
            if confirm == 'Yes':
                delete_articulo(id_art)
                actualizar_tabla_articulos(window)
                window['a_id'].update('')
                window['a_nombre'].update('')
                window['a_descripcion'].update('')
                window['a_precio'].update('')
                sg.popup("Artículo eliminado correctamente.")
        except Exception as e:
            sg.popup_error(f"Error al eliminar: {e}")

    if event == 'Limpiar Campos':
        window['a_id'].update('')
        window['a_nombre'].update('')
        window['a_descripcion'].update('')
        window['a_precio'].update('')

    # EVENTOS OFERTAS 
    if event == 'Insertar Oferta':
        try:
            insert_oferta(int(values['of_articulo']), int(values['of_usuario']), int(values['of_monto']))
            actualizar_tabla_ofertas(window)
            sg.popup("Oferta realizada.")
        except ValueError:
            sg.popup_error("Datos numéricos inválidos.")

    # EVENTOS COMENTARIOS 
    if event == 'Insertar Comentario':
        try:
            insert_comentario(int(values['cm_emisor']), int(values['cm_receptor']), values['cm_contenido'], int(values['cm_calificacion']))
            actualizar_tabla_comentarios(window)
            sg.popup("Comentario enviado.")
        except ValueError:
            sg.popup_error("IDs y calificación deben ser números.")

window.close()