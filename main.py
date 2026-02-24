import flet as ft
#se impoprta la libreria flet y abreviamos como ft

def main (page:ft.Page):
    #se define la funcion principal de la app
    #es la ventana donde se hace todo
    page.title = "Contador Flet"
    #cambia el titulo de la ventana
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    #centra los elementos verticalmente en la ventana

    txt_numero=ft.TextField(value="0", text_align=ft.TextAlign.RIGHT,width=100)
#se crea un campo de texto
#se alinea un numero ala derecha por TextAlign.RIGHT
#y el ancho del campo width100
    def restar(e):
        txt_numero.value = str(int(txt_numero.value)-1)
        #funcion que ejecuta la resta

    def sumar(e):
        txt_numero.value = str(int(txt_numero.value)+1)
        #funcion que ejecuta la suma

    page.add(
    #elemento de la apgina
        ft.Row(
            #contenido de la venatana
            [
                ft.IconButton(ft.icons.REMOVE,onClick=restar),
                #lista de elemntos de las filas
                    txt_numero,
                    #clcik al botn
                ft.IconButton(ft.icons.ADD, onClick=sumar),
                #campo que muestra el numero
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            #ejecuta la opcion sumar
        )
    )
ft.app(target=main)
#cierra la aplicacion