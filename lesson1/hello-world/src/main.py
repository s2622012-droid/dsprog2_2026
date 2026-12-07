import flet as ft


def main(page: ft.Page):
    # Hello World
    hello_world = ft.Text("Hello, World!", size=30)

    # カウンター表示用のオブジェクト
    counter = ft.Text("0", size=50, data=0)

    # +ボタンがクリックされた時に呼び出される関数
    def increment_click(e: ft.ControlEvent):
        counter.data += 1
        counter.value = str(counter.data)
        counter.update()

    # -ボタンがクリックされた時に呼び出される関数
    def decrement_click(e: ft.ControlEvent):
        counter.data -= 1
        counter.value = str(counter.data)
        counter.update()

    # +ボタンを描画エリアに追加
    page.floating_action_button = ft.FloatingActionButton(
        icon=ft.Icons.ADD, on_click=increment_click
    )

    # コンテンツを描画エリアに追加
    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Container(
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        hello_world,
                        counter,
                        ft.FloatingActionButton(
                            icon=ft.Icons.REMOVE, on_click=decrement_click
                        ),
                    ],
                ),
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main)