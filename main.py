import flet as ft
from db import main_db


def main(page: ft.Page):
    page.title = "Список задач"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ft.Colors.BLUE_GREY_50 # можно поменять цвет сайта
    page.padding = 15 # поменять отступ
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    filter_type = "all"

    task_list = ft.Column(spacing=10)

    def load_tasks():
        9
        task_list.controls.clear()

        for task_id, task_text, completed  in main_db.get_tasks(filter_type):
            task_list.controls.append(
                view_task(task_id, task_text, completed)
            )

        if len(task_list.controls)==0:
            task_list.controls.append(
                ft.TextField(
                    value="Список задач пуст",
                    read_only=True,
                    expand=True,
                    border=ft.InputBorder.NONE,
                    text_style=ft.TextStyle(
                        size=16,
                        color=ft.Colors.GREY_600
                    )
                )
            )
        

    def view_task(task_id, task_text, completed, ):
        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_task(task_id, e.control.value)
        )

        task_field = ft.TextField(
            value=task_text,
            read_only=True,
            expand=True,
            border=ft.InputBorder.NONE,
            text_style=ft.TextStyle(
                size=16,
                decoration=ft.TextDecoration.LINE_THROUGH if completed else None, # зачеркнутый текст при выполнении задачи
                color=ft.Colors.GREY_600 if completed else ft.Colors.BLACK # цвет меняется при выполнении задачи
            )
        )


        def enable_edit(e):
            task_field.read_only = not task_field.read_only
            page.update()

        def save_task(e):
            new_text = task_field.value.strip()

            if new_text:
                main_db.update_task_name(task_id, new_text)

            task_field.read_only = True
            load_tasks()

        def delete_task(e):
            main_db.delete_task(task_id)
            load_tasks()


        return ft.Container(
            content=ft.Row(
                [
                    checkbox,
                    task_field,
                    ft.IconButton(ft.Icons.EDIT, on_click=enable_edit),
                    ft.IconButton(ft.Icons.SAVE, on_click=save_task),
                    ft.IconButton(ft.Icons.DELETE, on_click=delete_task),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            padding=12,
            border_radius=12,
            bgcolor=ft.Colors.BLUE_GREY_50,
        )

    def toggle_task(task_id, is_completed):
        main_db.update_task_completed(task_id, int(is_completed))
        load_tasks()

    def add_task_db(e):
        task = task_input.value.strip()

        if not task:
            return

        main_db.add_task(task)
        task_input.value = ""
        load_tasks()

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_tasks()

    title = ft.Text(
        "Список задач",
        size=32,
        weight=ft.FontWeight.BOLD
    )

    task_input = ft.TextField(
        label="Введите задачу",
        hint_text="Например: Помыться",
        expand=True,
        border_radius=12,
        on_submit=add_task_db
    )

    task_button = ft.ElevatedButton(
        "Добавить",
        icon=ft.Icons.ADD,
        height=50,
        on_click=add_task_db
    )

    send_task = ft.Row(
        [task_input, task_button],
        spacing=10
    )

    filter_buttons = ft.Row(
        [
            ft.ElevatedButton("Все", on_click=lambda e: set_filter("all")),
            ft.ElevatedButton("Невыполненные", on_click=lambda e: set_filter("uncompleted")),
            ft.ElevatedButton("Выполненные", on_click=lambda e: set_filter("completed")),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=10
    )

    page.add(
        ft.Container(
            content=ft.Column(
                [
                    title,
                    send_task,
                    filter_buttons,
                    ft.Divider(),
                    task_list,
                ],
                spacing=20
            ),
            width=850,
            padding=25,
            border_radius=16,
            bgcolor=ft.Colors.WHITE,
        )
    )

    load_tasks()


if __name__ == "__main__":
    main_db.init_db()
    ft.run(main, view=ft.AppView.WEB_BROWSER)