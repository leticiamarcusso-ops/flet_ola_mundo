import flet as ft

def main(page:ft.Page):
    page.add(
        ft.Text(value="Leticia!!"),
        ft.ElevatedButton("Clique Aqui")
    )

ft.run(main)