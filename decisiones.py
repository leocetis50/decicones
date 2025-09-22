import flet as ft

def main(page: ft.Page):
    page.title = "🍑 Habitos"
    page.window_width = 420
    page.window_height = 720

    estado = {"actual" : "inicio"}  # cambia con tus propios estados

    titulo = ft.Text("🌟 Que habitos tienes??", size=28, weight="blod", color=ft.Colors.BLACK87)
    texto  = ft.Text("", size=18, color=ft.Colors.BLACK87)
    imagen = ft.Image(src="B:\actividad1\actividadf.png", width=100, height=100, fit=ft.ImageFit.CONTAIN, visible = True)

    btn_sigui = ft.ElevatedButton("Siguiente")
    btn_si   = ft.ElevatedButton("Sí")
    btn_no   = ft.ElevatedButton("No")
    btn_reset= ft.TextButton("Reiniciar", icon=ft.Icons.REFRESH)  # ✅ corregido
    botones  = ft.Row([btn_si, btn_no, btn_sigui], alignment=ft.MainAxisAlignment.CENTER, spacing=35)

    def mostrar_inicio():
        estado["actual"] = "inicio"
        page.bgcolor = ft.Colors.CYAN_ACCENT_200
        texto.value = "🛌 ¿Te despieratas temprano?"
        imagen.visible = False
        btn_si.visible = True
        btn_no.visible = True
        btn_sigui.visible = False
        page.update()

    def a_pregunta2_si():
        estado["actual"] = "p2_si"
        page.bgcolor = ft.Colors.GREEN_200
        texto.value = "🚴‍♂️Tienes actividad fisica regular??"
        imagen.visible = True
        page.update()

    def a_pregunta3_si():
        estado["actual"] = "p3_si"
        page.bgcolor = ft.Colors.AMBER_200
        texto.value = "🥤 Bebes la cantidad adecuada de agua al dia??"    
        imagen.visible = True
        page.update()


    def final_bueno():
        estado["actual"] = "final_bueno"
        texto.value = "✔ ¡Excelente! sigue asi."
        page.bgcolor = ft.Colors.DEEP_PURPLE_ACCENT_200   # ✅ corregido
        btn_sigui.visible = True
        btn_si.visible = False
        btn_no.visible = False
        page.update()

    def final_medio():
        estado["actual"] = "final_medio"
        texto.value = "🛌🚴Podrias mejorar en tus habitos de ejercicio y descanso"
        page.bgcolor = ft.Colors.AMBER_50   # ✅ corregido
        btn_si.visible = False
        btn_no.visible = False
        btn_sigui.visible = False
        page.update()

    def final_malo():
        estado["actual"] = "final_malo"
        texto.value = "Tienes que empezar por dormir temprano entre 10pm y 11pm🛌"
        page.bgcolor = ft.Colors.RED_50     # ✅ corregido
        btn_si.visible = False
        btn_no.visible = False
        btn_sigui.visible = False
        page.update()

    def on_si(e):
        if estado["actual"] == "inicio":
            a_pregunta2_si()
        elif estado["actual"] == "p2_si":
            final_bueno()

    def on_sigui(e):
        if estado["actual"] == "final_bueno":
            a_pregunta3_si()
        # agrega más elif para crecer tu historia

    def on_no(e):
        if estado["actual"] == "inicio":
            final_malo()
        elif estado["actual"] == "p2_si":
            final_medio()
        # agrega más elif para crecer tu historia
    
    def on_sigui(e):
        a_pregunta3_si

    def on_reset(e):
        mostrar_inicio()

    


    btn_si.on_click = on_si
    btn_no.on_click = on_no
    btn_reset.on_click = on_reset
    btn_sigui.on_click = on_sigui

    page.add(ft.Column([titulo, texto, imagen, botones, btn_reset],
                       alignment=ft.MainAxisAlignment.START,
                       horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                       spacing=16, expand=True))
    mostrar_inicio()

ft.app(target=main)