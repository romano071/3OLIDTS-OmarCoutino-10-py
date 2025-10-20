import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

HOST = "localhost"
PORT = 3306
USER = "root"
PASSWORD = ""
DATABASE = "formulario"

root = None
entryBusqueda = None
treeusuario = None

def conectar():
    return mysql.connector.connect(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DATABASE
    )

def getusuario():
    sql = """
        SELECT Id, Nombre AS Nombre, Apellido, Edad, Estatura, Telefono, Genero
        FROM usuario
        ORDER BY Id DESC;
    """
    
    cnx = None
    cur = None
    resultados = []
    
    try:
        cnx = conectar()
        cur = cnx.cursor(dictionary=True)
        cur.execute(sql)
        
        for fila in cur:
            resultados.append(fila)
            
    finally:
        if cur:
            try: 
                cur.close()
            except Exception: 
                pass
        if cnx:
            try: 
                cnx.close()
            except Exception: 
                pass
            
    return resultados

def buscarUsuarios(filtro):
    sql = """
        SELECT Id, Nombre AS Nombre, Apellido, Edad, Estatura, Telefono, Genero
        FROM usuario
        WHERE Nombre LIKE %s OR Apellido LIKE %s OR Telefono LIKE %s
        ORDER BY Id DESC;
    """
    
    cnx = None
    cur = None
    resultados = []
    
    try:
        cnx = conectar()
        cur = cnx.cursor(dictionary=True)
        parametro = f"%{filtro}%"
        cur.execute(sql, (parametro, parametro, parametro))
        
        for fila in cur:
            resultados.append(fila)
            
    finally:
        if cur:
            try: 
                cur.close()
            except Exception: 
                pass
        if cnx:
            try: 
                cnx.close()
            except Exception: 
                pass
            
    return resultados

def configurarTreeview(tree):
    # Configurar columnas del Treeview
    tree["columns"] = ("Id", "Nombre", "Apellido", "Edad", "Estatura", "Telefono", "Genero")
    
    # Configurar encabezados
    tree.heading("#0", text="")
    tree.heading("Id", text="ID")
    tree.heading("Nombre", text="Nombre")
    tree.heading("Apellido", text="Apellido")
    tree.heading("Edad", text="Edad")
    tree.heading("Estatura", text="Estatura")
    tree.heading("Telefono", text="Telefono")
    tree.heading("Genero", text="Genero")
    
    # Configurar columnas
    tree.column("#0", width=0, stretch=tk.NO)
    tree.column("Id", width=50, minwidth=50)
    tree.column("Nombre", width=120, minwidth=100)
    tree.column("Apellido", width=120, minwidth=100)
    tree.column("Edad", width=60, minwidth=50)
    tree.column("Estatura", width=80, minwidth=70)
    tree.column("Telefono", width=100, minwidth=90)
    tree.column("Genero", width=80, minwidth=70)

def llenarTreeview(tree, datos):
    # Limpiar treeview
    for item in tree.get_children():
        tree.delete(item)
    
    # Llenar con nuevos datos
    for usuario in datos:
        tree.insert("", tk.END, values=(
            usuario["Id"],
            usuario["Nombre"],
            usuario["Apellido"],
            usuario["Edad"],
            usuario["Estatura"],
            usuario["Telefono"],
            usuario["Genero"]
        ))

def btnBuscarClick():
    filtro = entryBusqueda.get().strip()
    
    try:
        if not filtro:
            resultados = getusuario()
        else:
            resultados = buscarUsuarios(filtro)
            
        llenarTreeview(treeusuario, resultados)
        
        if len(resultados) == 0:
            messagebox.showinfo("Sin resultados", "No se encontraron registros con ese criterio.")
            
    except Exception as ex:
        messagebox.showerror("Error", f"Error en la busqueda: {ex}")

def cargarusuario():
    try:
        lista = getusuario()
        llenarTreeview(treeusuario, lista)
    except Exception as ex:
        messagebox.showerror("Error", f"Error al cargar registros: {ex}")

def main():
    global root, entryBusqueda, treeusuario
    
    root = tk.Tk()
    root.title("Actividad 10 DBD - DataGridView")
    root.geometry("900x520")
    root.resizable(True, True)
    
    # Top bar (búsqueda)
    frmTop = tk.Frame(root)
    frmTop.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
    
    tk.Label(frmTop, text="Busqueda (nombre, apellidos o telefono):").pack(side=tk.LEFT)
    entryBusqueda = tk.Entry(frmTop, width=40)
    entryBusqueda.pack(side=tk.LEFT, padx=8)
    
    btnBuscar = tk.Button(frmTop, text="Buscar", command=btnBuscarClick)
    btnBuscar.pack(side=tk.LEFT, padx=5)
    
    btnVerTodos = tk.Button(frmTop, text="Ver Todos", command=cargarusuario)
    btnVerTodos.pack(side=tk.LEFT)
    
    # Grid
    frmGrid = tk.Frame(root)
    frmGrid.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
    
    treeusuario = ttk.Treeview(frmGrid)
    treeusuario.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    
    vsb = ttk.Scrollbar(frmGrid, orient="vertical", command=treeusuario.yview)
    hsb = ttk.Scrollbar(frmGrid, orient="horizontal", command=treeusuario.xview)
    treeusuario.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
    
    vsb.pack(side=tk.RIGHT, fill=tk.Y)
    hsb.pack(side=tk.BOTTOM, fill=tk.X)
    
    configurarTreeview(treeusuario)
    
    # Cargar registros al iniciar
    cargarusuario()
    
    root.mainloop()

# --- Main ---
if __name__ == "__main__":
    main()