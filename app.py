from tkinter import * 
from tkinter import ttk, messagebox
import sqlite3



# Always Remember to activate your virtual environment (.\venv\Scripts\Activate.ps1)


class crud():
    """
    Implementa uma interface CRUD (Create, Read, Update, Delete) para gerenciar alunos.
    Usa SQLite para persistência e Tkinter para interface gráfica.
    """

    def __init__(self):
        """
        Inicializa a aplicação CRUD.
        Configura a janela principal, cria variáveis, containers e popula a tabela.
        
        Sequência de inicialização:
        1. Configura janela (título, tamanho, etc)
        2. Cria variáveis (ID)
        3. Inicializa containers/frames
        4. Cria interface (botões, campos, etc)
        5. Cria/verifica banco de dados
        6. Popula tabela com dados
        """
        self.root = Tk()
        self.root.title("CRUD Application")
        # aumentei a altura para 650 para garantir espaço suficiente
        # para os dois containers e evitar corte do último item do Treeview
        self.root.geometry(self.window_center(self.root,800,650))
        # permitir que o usuário redimensione a janela (ajuda a ver todas as colunas)
        self.root.resizable(True, True)
        self.root.config(bg="Black")

        #variables
        self.var_id = StringVar()
        self.var_id.set("?")

        #initialize containers
        self.containers()
        #initialize items in container 01
        self.itens_conteiner01()
        #initialize items in container 02
        self.items_conteiner02()
        #add data to table
        # ensure DB/table exists, then populate table
        self.ensure_db()
        self.add_data_table()
        
        


        self.root.mainloop() # The window will be displayed until closed by the user

    def containers(self):
        """
        Cria e configura os dois containers principais da interface:
        - container01: Área superior com formulário e botões (altura fixa)
        - container02: Área inferior com a tabela de dados (expansível)

        Configuração de layout:
        - container01 tem altura fixa (não propaga tamanho dos filhos)
        - container02 expande para preencher espaço restante
        """
        self.fr_container01 = Frame(self.root,
                                    height=300,
                                    width=800, 
                                    bg="gray")
        
        self.fr_container02 = Frame(self.root,
                                    height=350,
                                    width=800, 
                                    bg="black")
        

        # Keep the top container at fixed height but allow the
        # bottom container to expand so the Treeview can show all headings
        self.fr_container01.pack(fill=X)
        # allow container02 to expand vertically/horizontally with the window
        self.fr_container02.pack(fill=BOTH, expand=YES)
        # keep container01 fixed size (don't let children change it)
        self.fr_container01.propagate(0)
        # allow container02 to propagate (so it grows to fit the Treeview)
        # (removed the propagate(0) that could clip the Treeview)

    def itens_conteiner01(self):
        """
        Cria e organiza todos os elementos do formulário no container superior:
        
        Subcontainers:
        - Title: Título da aplicação
        - User Info: Campos do formulário (ID, Nome, Email, Curso, Preço)
        - Buttons: Botões de ação (Add, Update, Delete)

        Layout:
        - Campos organizados em grid (matriz)
        - Botões centralizados na parte inferior
        - Labels e Entry fields alinhados
        """

        # creating sub containers

        self.fr_container_title = Frame(self.fr_container01,
                                        height=50,
                                        width=800,
                                        bg=self.fr_container01.cget("bg"))
        self.fr_container_user_info = Frame(self.fr_container01,
                                        height=50,
                                        width=800,
                                        bg=self.fr_container01.cget("bg"))
        self.fr_container_buttons = Frame(self.fr_container01,
                                        height=50,
                                        width=800,
                                        bg=self.fr_container01.cget("bg"))
        


        # items for title container
        self.lb_title = Label(self.fr_container_title,
                              text="CRUD Application",
                              font=("Arial", 18, "bold"),
                              bg=self.fr_container_title.cget("bg"),
                              fg="black")
        

        # items for user info container

        # ID
        self.lb_id = Label(self.fr_container_user_info, # student ID
                           text="ID:",
                           font=("Arial", 10),
                           bg=self.fr_container_user_info.cget("bg"),
                           fg="black")
        
        self.lb_id_value = Label(self.fr_container_user_info,
                                 textvariable=self.var_id,
                                 font=("Arial", 10),
                                 bg=self.fr_container_user_info.cget("bg"),
                                 fg="black")
        
        # Name
        
        self.lb_name = Label(self.fr_container_user_info, # student Name
                           text="Name:",
                           font=("Arial", 10),
                           bg=self.fr_container_user_info.cget("bg"),
                           fg="black")
        
        self.lb_name_value = Entry(self.fr_container_user_info,
                                font=("Arial", 10),
                                bg="white",
                                fg="black",
                                width=20,
                                insertbackground="black",
                                highlightthickness=1,
                                highlightcolor="yellow") # insertbackground changes the cursor color
        
        
        # Email
        self.lb_email = Label(self.fr_container_user_info, # student Email
                           text="Email:",
                           font=("Arial", 10),
                           bg=self.fr_container_user_info.cget("bg"),
                           fg="black")

        self.lb_email_value = Entry(self.fr_container_user_info,
                                font=("Arial", 14),
                                bg="white",
                                fg="black",
                                width=20,
                                insertbackground="black",
                                highlightthickness=1,  
                                highlightcolor="yellow")
        
        # Course
        
        self.lb_course = Label(self.fr_container_user_info, # student Course
                           text="Course:",
                           font=("Arial", 14),
                           bg=self.fr_container_user_info.cget("bg"),
                           fg="black")
        
        self.lb_course_value = Entry(self.fr_container_user_info,
                                font=("Arial", 10),
                                bg="white",
                                fg="black",
                                width=20,
                                insertbackground="black",
                                highlightthickness=1,
                                highlightcolor="yellow")
        
        # Price
        
        self.lb_price = Label(self.fr_container_user_info, # student Price
                           text="Price:",
                           font=("Arial", 10),
                           bg=self.fr_container_user_info.cget("bg"),
                           fg="black")

        self.lb_price_value = Entry(self.fr_container_user_info,
                                 font=("Arial", 10),
                                 bg="white",
                                 fg="black",
                                 width=20,
                                 insertbackground="black",
                                 highlightthickness=1,
                                 highlightcolor="yellow") # insertbackground changes the cursor color
        

        # Buttons for buttons container
        self.btn_add = Button(self.fr_container_buttons,
                            text="Add",
                            font=("Arial", 10),
                            bg="green",
                            command=self.add_record)
        
        self.btn_update = Button(self.fr_container_buttons,
                            text="Update",
                            font=("Arial", 10),
                            bg="blue",
                            command=self.update_record)
        
        self.btn_delete = Button(self.fr_container_buttons,
                            text="Delete",
                            font=("Arial", 10),
                            bg="red",
                            command=self.delete_record)

        # Positioning containers

        self.fr_container_title.pack(anchor="w")
        self.fr_container_user_info.pack(anchor="w")
        self.fr_container_buttons.pack(anchor="w", padx=300)

        # Positioning items in title container
        self.lb_title.pack()

        # Positioning items in user info container
        self.lb_id.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.lb_id_value.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        self.lb_name.grid(row=0, column=2, padx=10, pady=10, sticky="w")
        self.lb_name_value.grid(row=0, column=3, padx=10, pady=10, sticky="w")
        self.lb_email.grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.lb_email_value.grid(row=1, column=1, padx=10, pady=10, sticky="w")
        self.lb_course.grid(row=1, column=2, padx=10, pady=10, sticky="w")
        self.lb_course_value.grid(row=1, column=3, padx=10, pady=10, sticky="w")
        self.lb_price.grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.lb_price_value.grid(row=2, column=1, padx=10, pady=10, sticky="w")

        # Positioning items in buttons container
        self.btn_add.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.btn_update.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        self.btn_delete.grid(row=0, column=2, padx=10, pady=10, sticky="w")



        self.fr_container_title.pack()

   
   
   
    def items_conteiner02(self): 
        """
        Configura a tabela (Treeview) que mostra os registros do banco:
        
        Elementos:
        - Treeview com 5 colunas (ID, Nome, Email, Curso, Preço)
        - Barra de rolagem horizontal
        - Binding para seleção de linha

        Configuração:
        - Larguras de coluna otimizadas
        - Alinhamentos personalizados (centro para ID, direita para Preço)
        - Scrollbar horizontal para ver todas as colunas
        """
        self.treeview = ttk.Treeview(self.fr_container02,
                                     columns=("ID", "Name", "Email", "Course", "Price"),
                                     show="headings",
                                     height=15)
        
        self.treeview.heading("ID", text="ID")
        self.treeview.heading("Name", text="Name")
        self.treeview.heading("Email", text="Email")
        self.treeview.heading("Course", text="Course")
        self.treeview.heading("Price", text="Price")

        # set sensible column widths so headings are visible
        self.treeview.column("ID", width=50, anchor="center")
        self.treeview.column("Name", width=160, anchor="w")
        self.treeview.column("Email", width=240, anchor="w")
        self.treeview.column("Course", width=160, anchor="w")
        self.treeview.column("Price", width=80, anchor="e")

        # add horizontal scrollbar to allow seeing all columns when window is narrow
        self.h_scroll = Scrollbar(self.fr_container02, orient=HORIZONTAL, command=self.treeview.xview)
        self.treeview.configure(xscrollcommand=self.h_scroll.set)

        # pack the treeview and scrollbar; reduce top/bottom padding so scrollbar fits
        self.treeview.pack(fill=BOTH, expand=YES , padx=10, pady=(10,0))
        self.h_scroll.pack(fill=X, side=BOTTOM, padx=10, pady=(0,10))
        # bind selection to populate inputs
        self.treeview.bind("<<TreeviewSelect>>", self.on_tree_select)

    def ensure_db(self):
        """
        Garante que o banco de dados e a tabela existam.
        
        Operações:
        1. Conecta/cria banco SQLite (alunos.db)
        2. Cria tabela 'alunos' se não existir
        3. Define estrutura: id, name, email, course, price

        Tratamento de erro:
        - Captura e loga qualquer erro de criação
        """
        try:
            conn = sqlite3.connect("alunos.db")
            cur = conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS alunos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT,
                    course TEXT,
                    price REAL
                )
                """
            )
            conn.commit()
            cur.close()
            conn.close()
        except Exception as e:
            print("Error creating DB/table:", e)

    def on_tree_select(self, event):
        """
        Manipula o evento de seleção na Treeview.
        Quando uma linha é selecionada, preenche o formulário com seus dados.

        Parâmetros:
        - event: Evento de seleção (não usado diretamente)

        Comportamento:
        1. Pega a linha selecionada
        2. Extrai valores das colunas
        3. Preenche campos do formulário
        4. Ignora silenciosamente seleções inválidas
        """
        sel = self.treeview.selection()
        if not sel:
            return
        item = sel[0]
        vals = self.treeview.item(item, "values")
        try:
            # assume columns: id, name, email, course, price
            self.var_id.set(str(vals[0]))
            self.lb_name_value.delete(0, END)
            self.lb_name_value.insert(0, vals[1])
            self.lb_email_value.delete(0, END)
            self.lb_email_value.insert(0, vals[2])
            self.lb_course_value.delete(0, END)
            self.lb_course_value.insert(0, vals[3])
            self.lb_price_value.delete(0, END)
            self.lb_price_value.insert(0, vals[4])
        except Exception:
            # ignore malformed selection
            pass

    def clear_inputs(self):
        """
        Limpa todos os campos do formulário.
        
        Campos limpos:
        - ID (volta para "?")
        - Nome (vazio)
        - Email (vazio)
        - Curso (vazio)
        - Preço (vazio)

        Uso: Chamado após operações de BD ou para novo registro
        """
        self.var_id.set("?")
        self.lb_name_value.delete(0, END)
        self.lb_email_value.delete(0, END)
        self.lb_course_value.delete(0, END)
        self.lb_price_value.delete(0, END)

    def add_record(self):
        """
        Adiciona um novo registro ao banco de dados.
        
        Processo:
        1. Valida entrada (nome é obrigatório)
        2. Coleta valores dos campos
        3. Insere no banco
        4. Limpa formulário
        5. Atualiza tabela

        Validações:
        - Nome não pode ser vazio
        - Preço pode ser vazio (será NULL)
        """
        name = self.lb_name_value.get().strip()
        email = self.lb_email_value.get().strip()
        course = self.lb_course_value.get().strip()
        price = self.lb_price_value.get().strip()

        if not name:
            messagebox.showwarning("Validation", "Name is required")
            return

        try:
            conn = sqlite3.connect("alunos.db")
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO alunos (name, email, course, price) VALUES (?, ?, ?, ?)",
                (name, email, course, price or None),
            )
            conn.commit()
            cur.close()
            conn.close()
            self.clear_inputs()
            self.add_data_table()
        except Exception as e:
            messagebox.showerror("DB error", f"Erro ao adicionar: {e}")

    def update_record(self):
        """
        Atualiza um registro existente no banco.
        
        Processo:
        1. Verifica se há registro selecionado
        2. Coleta valores dos campos
        3. Atualiza registro no banco usando ID
        4. Limpa formulário
        5. Atualiza tabela

        Validações:
        - Deve haver um registro selecionado (ID não "?")
        """
        id_ = self.var_id.get()
        if id_ == "?":
            messagebox.showwarning("Selection", "Select a record to update")
            return
        name = self.lb_name_value.get().strip()
        email = self.lb_email_value.get().strip()
        course = self.lb_course_value.get().strip()
        price = self.lb_price_value.get().strip()

        try:
            conn = sqlite3.connect("alunos.db")
            cur = conn.cursor()
            cur.execute(
                "UPDATE alunos SET name=?, email=?, course=?, price=? WHERE id=?",
                (name, email, course, price or None, id_),
            )
            conn.commit()
            cur.close()
            conn.close()
            self.clear_inputs()
            self.add_data_table()
        except Exception as e:
            messagebox.showerror("DB error", f"Erro ao atualizar: {e}")

    def delete_record(self):
        """
        Remove um registro do banco de dados.
        
        Processo:
        1. Verifica se há registro selecionado
        2. Pede confirmação do usuário
        3. Remove registro do banco
        4. Limpa formulário
        5. Atualiza tabela

        Validações:
        - Deve haver um registro selecionado (ID não "?")
        - Usuário deve confirmar a exclusão
        """
        id_ = self.var_id.get()
        if id_ == "?":
            messagebox.showwarning("Selection", "Select a record to delete")
            return
        if not messagebox.askyesno("Confirm", "Remove selected record?"):
            return
        try:
            conn = sqlite3.connect("alunos.db")
            cur = conn.cursor()
            cur.execute("DELETE FROM alunos WHERE id=?", (id_,))
            conn.commit()
            cur.close()
            conn.close()
            self.clear_inputs()
            self.add_data_table()
        except Exception as e:
            messagebox.showerror("DB error", f"Erro ao remover: {e}")


    def update_table(self):
        """
        Busca todos os registros no banco de dados.
        
        Processo:
        1. Conecta ao banco SQLite
        2. Executa SELECT em 'alunos'
        3. Retorna todos os registros

        Retorno:
        - Lista de tuplas com registros
        - Lista vazia em caso de erro
        """
        try:
            conection = sqlite3.connect("alunos.db")

            query = "SELECT * FROM alunos"

         

            cursor = conection.cursor()
            cursor.execute(query)
            
            registro = cursor.fetchall()

            cursor.close()
            conection.close()

            return registro
        
        except Exception as e:
            # mostra o erro no console e retorna lista vazia para evitar TypeError
            print("Error to conect to database:", e)
            return []


    def add_data_table(self):
        """
        Atualiza a Treeview com dados do banco.
        
        Processo:
        1. Busca registros no banco (update_table)
        2. Limpa Treeview atual
        3. Insere registros atualizados
        
        Tratamento:
        - Ignora registros None silenciosamente
        - Log de registros inválidos no console
        """
        registros = self.update_table()

        for i in self.treeview.get_children():
            self.treeview.delete(i)

        for registro in registros:
            if registro == None:
                print(registro)
            self.treeview.insert("", END, values=registro)

    def window_center(self,window,width,height):
        """
        Calcula a posição central para uma janela na tela.
        
        Parâmetros:
        - window: Janela Tkinter a ser centralizada
        - width: Largura desejada da janela
        - height: Altura desejada da janela

        Retorno:
        - String de geometria no formato "WxH+X+Y"
        - W,H: Dimensões da janela
        - X,Y: Coordenadas para centralizar
        """
        window = window
        width = width
        height = height

        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        posx = (screen_width // 2) - (width // 2)
        posy = (screen_height // 2) - (height // 2)

        center = f"{width}x{height}+{posx}+{posy}"
        return center







    


crud()