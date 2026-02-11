import flet as ft

def main(page:ft.Page):
    page.title = "Meu primeiro app Flet"
    page.bgcolor = "#cd05fa"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(
        ft.Text(value="Leticia!!"),
        ft.ElevatedButton("Clique Aqui")
    )

ft.run(main)