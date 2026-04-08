class Carga:

    """Representa una carga eléctrica con su valor y posición en el plano."""
    
    def __init__(self, carga, posicionX, posicionY):
        self.carga = carga
        self.posicionX = posicionX
        self.posicionY = posicionY
        
    def obtenerPosicionX(self):
        return self.posicionX
    
    def obtenerPosicionY(self):
        return self.posicionY
    
    def obtenerCarga(self):
        return self.carga