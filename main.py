import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from vista.sistemaVuelos import Ui_MainWindow
from controlador.usuariosController import UsuariosController

class VentanaPrincipal(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Instancia del controlador
        self.controller = UsuariosController()

        # Ejemplo: listar usuarios al iniciar
        usuarios = self.controller.obtenerUsuarios()
        print("Usuarios registrados:", usuarios)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec_())
