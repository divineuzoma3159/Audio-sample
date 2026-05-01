from logging import disable

import flet as ft
from flet import MainAxisAlignment, CrossAxisAlignment


def main(page: ft.Page):
    page.window.width = 600
    page.window.height = 600
    page.run_task(page.window.center)
    page.window.update()
    page.title =  "Audio Sample"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER


    header_contain = ft.Text(
        "Audio Sample",
        size=25,
        text_align=ft.TextAlign.CENTER,
    )
    headers = ft.Container(
        header_contain,
        bgcolor = "blue",
        padding = ft.Padding(10,10,10,10),
        width = 600,
        height = 60,
        border_radius= 10,

    )

    file = ft.Text(
        "Choose a file",
         size = 25,
    )
    text_box = ft.TextField(
        hint_text = "Choose a file",
        border_color =  "white",
        disabled = True,
        read_only = True,
    )
    button1 = ft.FilledButton(
        "Select a file",
        bgcolor = "blue",
        color = "white",
    )
    button2 = ft.FilledButton(
        "Transcribe",
        bgcolor="blue",
        color="white",
    )
    contain_all1 = ft.Container(
        ft.Column(controls=[
            file,
            text_box,
            ft.Row(controls=[button1,button2], spacing=20),
            ],
            spacing=30,
        ),
    )

    trans = ft.Text("Transcription")
    trans_box = ft.TextField(
       hint_text= "Transcription goes here",
        width= 600,
        height = 200,
        multiline = True,
        read_only = True,
    )
    trans_contain = ft.Container(
        ft.Column(controls=[
            trans,
            trans_box,
        ],
            spacing=30,
        )
    )

    page.add(
        ft.Column(controls=[
            headers,
            contain_all1,
            trans_contain,
        ],
        spacing=40,
        ),

    )



ft.run(main, view=ft.AppView.WEB_BROWSER)