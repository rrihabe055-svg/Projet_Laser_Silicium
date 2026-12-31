"""Bilan énergétique simplifié du silicium soumis à une impulsion laser."""


class Laser:
    def __init__(self, puissance, duree):
        self.puissance = puissance
        self.duree = duree

    @property
    def puissance(self):
        return self._puissance

    @puissance.setter
    def puissance(self, valeur):
        if valeur <= 0:
            raise ValueError("La puissance doit être positive.")
        self._puissance = float(valeur)

    @property
    def duree(self):
        return self._duree

    @duree.setter
    def duree(self, valeur):
        if valeur <= 0:
            raise ValueError("La durée doit être positive.")
        self._duree = float(valeur)

    def energie_incidente(self):
        return self.puissance * self.duree

    def __str__(self):
        return f"Laser(P={self.puissance} W, durée={self.duree} s)"


class Silicium:
    # Valeurs indicatives pour un modèle pédagogique simplifié
    rho = 2330.0
    cp = 700.0
    T0 = 300.0
    Tf = 1687.0
    Lf = 1.8e6

    def __init__(self, surface, epaisseur, reflectivite):
        self.surface = surface
        self.epaisseur = epaisseur
        self.reflectivite = reflectivite

    @property
    def surface(self):
        return self._surface

    @surface.setter
    def surface(self, valeur):
        if valeur <= 0:
            raise ValueError("La surface doit être positive.")
        self._surface = float(valeur)

    @property
    def epaisseur(self):
        return self._epaisseur

    @epaisseur.setter
    def epaisseur(self, valeur):
        if valeur <= 0:
            raise ValueError("L'épaisseur doit être positive.")
        self._epaisseur = float(valeur)

    @property
    def reflectivite(self):
        return self._reflectivite

    @reflectivite.setter
    def reflectivite(self, valeur):
        if not 0 <= valeur <= 1:
            raise ValueError("La réflectivité doit être comprise entre 0 et 1.")
        self._reflectivite = float(valeur)

    def masse(self):
        return self.rho * self.surface * self.epaisseur

    def energie_absorbee(self, energie_incidente):
        return (1 - self.reflectivite) * energie_incidente

    def energie_chauffage(self):
        return self.masse() * self.cp * (self.Tf - self.T0)

    def energie_fusion(self):
        return self.masse() * self.Lf

    def energie_totale(self):
        return self.energie_chauffage() + self.energie_fusion()

    def __str__(self):
        return (f"Silicium(S={self.surface} m², e={self.epaisseur} m, "
                f"R={self.reflectivite})")


class BilanEnergetique:
    def __init__(self, laser, silicium):
        self.laser = laser
        self.silicium = silicium

    def energie_seuil(self):
        fraction_absorbee = 1 - self.silicium.reflectivite
        if fraction_absorbee == 0:
            return float("inf")
        return self.silicium.energie_totale() / fraction_absorbee

    def verifier_fusion(self):
        e_abs = self.silicium.energie_absorbee(
            self.laser.energie_incidente()
        )
        return e_abs >= self.silicium.energie_totale()

    def afficher_resultats(self):
        e_inc = self.laser.energie_incidente()
        e_abs = self.silicium.energie_absorbee(e_inc)
        q_tot = self.silicium.energie_totale()
        print("\n--- Résultats du bilan énergétique ---")
        print(f"Énergie incidente : {e_inc:.8f} J")
        print(f"Énergie absorbée  : {e_abs:.8f} J")
        print(f"Énergie nécessaire: {q_tot:.8f} J")
        print(f"Énergie seuil     : {self.energie_seuil():.8f} J")
        if self.verifier_fusion():
            print("Conclusion : fusion atteinte dans le modèle.")
        else:
            print("Conclusion : fusion non atteinte dans le modèle.")


if __name__ == "__main__":
    print("Bilan énergétique du silicium soumis à une impulsion laser")
    print("Entrez les données en unités SI.")
    P = float(input("Puissance du laser (W) : "))
    t = float(input("Durée de l'impulsion (s) : "))
    S = float(input("Surface chauffée (m²) : "))
    e = float(input("Épaisseur chauffée (m) : "))
    R = float(input("Réflectivité (entre 0 et 1) : "))

    laser = Laser(P, t)
    silicium = Silicium(S, e, R)
    bilan = BilanEnergetique(laser, silicium)
    bilan.afficher_resultats()
