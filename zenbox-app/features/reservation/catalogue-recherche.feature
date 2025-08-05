# language: fr

Fonctionnalité: Catalogue et recherche de boxes
  En tant que visiteur du site Zenbox
  Je veux parcourir le catalogue de boxes disponibles
  Afin de trouver un box adapté à mes besoins de stockage

  Contexte:
    Étant donné que je suis sur la page d'accueil de Zenbox
    Et que l'entrepôt dispose de 50 boxes au total
    Et que 35 boxes sont actuellement disponibles

  Scénario: Affichage de la grille de boxes disponibles
    Quand je consulte le catalogue
    Alors je vois une grille de boxes avec leurs photos
    Et chaque box affiche sa surface en m²
    Et chaque box affiche son prix mensuel en euros
    Et les boxes disponibles sont visuellement distingués des boxes occupés
    Et je vois un badge "Disponible" sur les boxes libres

  Scénario: Filtrage des boxes par surface
    Quand je sélectionne le filtre "Surface" 
    Et que je choisis entre "5 m²" et "10 m²"
    Alors je ne vois que les boxes ayant une surface comprise entre 5 et 10 m²
    Et le nombre de résultats filtrés est affiché
    Et je peux réinitialiser les filtres

  Scénario: Indicateur de rareté pour les boxes populaires
    Étant donné qu'il reste seulement 2 boxes de 10 m² disponibles
    Quand je consulte les boxes de 10 m²
    Alors je vois un indicateur d'urgence "Plus que 2 disponibles !"
    Et l'indicateur est affiché en couleur orange d'alerte

  Scénario: Tri des boxes par prix
    Quand je sélectionne "Trier par prix croissant"
    Alors les boxes sont affichés du moins cher au plus cher
    Et le prix le plus bas est affiché en premier
    Et je peux inverser le tri en "prix décroissant"

  @mobile
  Scénario: Affichage responsive sur mobile
    Étant donné que j'utilise un appareil mobile
    Quand je consulte le catalogue
    Alors les boxes sont affichés en colonne unique
    Et les filtres sont accessibles via un menu déroulant
    Et toutes les informations restent lisibles