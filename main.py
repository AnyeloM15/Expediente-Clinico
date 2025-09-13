import flet as ft
from contact_manager import ContactManager

def create_form():
    global selected_row
    selected_row = None

    data = ContactManager()

    name = ft.TextField(label="Nombre", border_color = "purple")

    age = ft.TextField(label="Edad", border_color = "purple", input_filter=ft.NumbersOnlyInputFilter(), max_length=2)

    email = ft.TextField(label="Email", border_color = "purple")

    phone = ft.TextField(label="Telefono", border_color = "purple", input_filter=ft.NumbersOnlyInputFilter(), max_length=10)

    search = ft.TextField(
        label="Buscar por nombre",
        suffix_icon= ft.Icons.SEARCH,
        border_color= "purple",
        label_style=ft.TextStyle(color="white"),
    )

    data_table = ft.DataTable(
        expand = True,
        border_radius=10,
        show_checkbox_column= True,
        columns=[
            ft.DataColumn(ft.Text("Nombre", color="Purple", weight="bold")),
            ft.DataColumn(ft.Text("Edad", color="Purple", weight="bold")),
            ft.DataColumn(ft.Text("Email", color="Purple", weight="bold")),
            ft.DataColumn(ft.Text("Telefono", color="Purple", weight="bold")),
        ]
    )

    def show_data():
        data_table.rows = []
        for x in data.get_contacts():
            data_table.rows.append(
                ft.DataRow(
                    on_select_changed= get_index,
                    cells=[
                        ft.DataCell(ft.Text(x[1])),
                        ft.DataCell(ft.Text(str(x[2]))),
                        ft.DataCell(ft.Text(x[3])),
                        ft.DataCell(ft.Text(str(x[4]))),
                    ]
                )
            )

    def add_contact(e):
        global selected_row
        name_value = name.value
        age_value = age.value
        email_value = email.value
        phone_value = phone.value

        if len(name_value) and len(age_value) and len(email_value) and len(phone_value):
            contact_exist = False
            for row in data.get_contacts():
                if row[1] == name_value:
                    contact_exist = True
                    break
            if not contact_exist:
                data.add_contact(name_value, email_value, int(phone_value), int(age_value))
                print(f"✅ Nuevo contacto '{name_value}' agregado")
                clean_fields()
                selected_row = None
                show_data()
                data_table.update()
            else:
                print(f"⚠️ El contacto '{name_value}' ya existe")
        else:
            print("⚠️ Por favor completa todos los campos")

    def get_index(e):
        global selected_row
        
        # Obtener el nombre de la fila
        name_value = e.control.cells[0].content.value
        
        if e.control.selected:
            # La fila fue seleccionada, buscar los datos completos
            for row in data.get_contacts():
                if row[1] == name_value:
                    selected_row = row
                    print(f"✅ Fila seleccionada: {selected_row[1]}")
                    break
        else:
            # Solo mostrar mensaje si realmente había una selección previa
            if selected_row and selected_row[1] == name_value:
                selected_row = None
                print("❌ Selección removida")
    
    def edit_fields(e):
        global selected_row
        if selected_row:
            name.value = selected_row[1]
            age.value = str(selected_row[2])
            email.value = selected_row[3]
            phone.value = str(selected_row[4])
            name.update()
            age.update()
            email.update()
            phone.update()
            print(f"📝 Datos cargados para editar: '{selected_row[1]}'")
        else:
            print("⚠️ Por favor selecciona una fila primero marcando el checkbox")

    def update_contact(e):
        global selected_row
        if selected_row and name.value and age.value and email.value and phone.value:
            old_name = selected_row[1]
            data.update_contact(old_name, email.value, int(phone.value), int(age.value))
            print(f"✅ Contacto '{old_name}' actualizado exitosamente")
            clean_fields()
            selected_row = None
            show_data()
            data_table.update()
        else:
            if not selected_row:
                print("⚠️ Por favor selecciona una fila primero")
            else:
                print("⚠️ Por favor completa todos los campos")

    def delete_contact(e):
        global selected_row
        if selected_row:
            contact_name = selected_row[1]
            data.delete_contact(contact_name)
            print(f"🗑️ Contacto '{contact_name}' eliminado")
            clean_fields()
            selected_row = None
            show_data()
            data_table.update()
        else:
            print("⚠️ Por favor selecciona una fila primero")

    def clean_fields():
        name.value = ""
        age.value = ""
        email.value = ""
        phone.value = ""
        name.update()
        age.update()
        email.update()
        phone.update()

    form = ft.Container(
        bgcolor="#222222",
        border_radius=10,
        col=4,
        padding=10,
        expand=True,
        alignment=ft.alignment.center,
        content = ft.Column(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("Expediente Clinico", size=40, color="white", text_align="center"),
                name,
                age,
                email,
                phone,
                ft.Container(
                    content = ft.Row(
                        spacing=10,
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.ElevatedButton(
                                text="Nuevo",
                                icon=ft.Icons.ADD,
                                color="white",
                                bgcolor="purple",
                                on_click=add_contact, 
                            ),
                            ft.ElevatedButton(
                                text="Editar",
                                icon=ft.Icons.EDIT,
                                color="white",
                                bgcolor="blue",
                                on_click=edit_fields,
                            ),
                            ft.ElevatedButton(
                                text="Guardar",
                                icon=ft.Icons.SAVE,
                                color="white",
                                bgcolor="green",
                                on_click=update_contact,
                            ),
                            ft.ElevatedButton(
                                text="Eliminar",
                                icon=ft.Icons.DELETE,
                                color="white",
                                bgcolor="red",
                                on_click=delete_contact,
                            ),
                        ]
                    ),
                ),
            ]
        )
    )

    table = ft.Container(
        bgcolor="#222222",
        border_radius=10,
        col=8,
        expand=True,
        alignment=ft.alignment.center,
        content= ft.Column(
            controls=[
                ft.Container(
                    padding=10,
                    content=ft.Row(
                        controls=[
                            search,
                            ft.IconButton(
                                tooltip="Editar", 
                                icon=ft.Icons.EDIT, 
                                icon_color="white", 
                                bgcolor="purple",
                                on_click=edit_fields
                            ),
                            ft.IconButton(tooltip = "Descargar PDF", icon=ft.Icons.PICTURE_AS_PDF, icon_color="white", bgcolor="purple"),
                            ft.IconButton(tooltip = "Descargar en Excel", icon=ft.Icons.SAVE_ALT, icon_color="white", bgcolor="purple"),
                        ]
                    )
                ),
                ft.Column(
                    expand=True,
                    scroll=ft.ScrollMode.AUTO,
                    controls=[
                        ft.ResponsiveRow([
                            data_table
                        ])
                    ]
                )
            ]
        )
    )

    # Cargar datos iniciales
    show_data()

    return ft.ResponsiveRow(
        controls=[
            form,
            table,
        ],
        expand=True,
    )

def main(page: ft.Page):
    page.bg_color = "black"
    page.title = "Expediente Clinico"
    page.window_width = 1100
    page.window_height = 500
    page.padding = 10
    
    form_content = create_form()
    page.add(form_content)
    
    # Cargar datos iniciales después de que la página esté cargada
    page.update()

ft.app(main)
