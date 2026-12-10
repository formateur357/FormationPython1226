# TP 2.5 — Correction UML de BiblioPy

| Classe | Responsabilités | Collaborateurs |
| --- | --- | --- |
| Document (abstraite) | Porter le titre, la disponibilité et le contrat de durée | Livre, DVD, Emprunt |
| Livre / DVD | Donner une durée de 21 ou 7 jours | Document |
| Adherent | Porter l'identité, les prêts actifs et le quota de deux | Emprunt |
| Emprunt | Associer un adhérent à un document et calculer la date de retour prévue | Adherent, Document |
| Bibliotheque | Inscrire les documents, vérifier la disponibilité et le quota, enregistrer le prêt | Document, Adherent, Emprunt |
| Amende | Calculer le tarif selon une règle interchangeable | Bibliotheque, AmendeLivre, AmendeDVD |

```mermaid
classDiagram
    class Document {
        <<abstract>>
        +str titre
        +bool disponible
        +duree_pret() int
    }
    class Livre
    class DVD
    class Adherent {
        +str nom
        +int QUOTA
    }
    class Emprunt {
        +date date_pret
        +retour_prevu() date
    }
    class Bibliotheque {
        +ajouter(document)
        +emprunter(adherent, titre, jour) Emprunt
    }
    class Amende {
        <<abstract>>
        +calculer(jours_retard) float
    }
    Document <|-- Livre
    Document <|-- DVD
    Bibliotheque "1" o-- "0..*" Document
    Adherent "1" -- "0..2" Emprunt : prêts actifs
    Emprunt "0..1" --> "1" Document : prêt actif
    Bibliotheque ..> Amende : utilise
    Amende <|-- AmendeLivre
    Amende <|-- AmendeDVD
```

```mermaid
sequenceDiagram
    actor Alice
    participant B as Bibliotheque
    participant D as Livre Dune
    participant A as Adherent
    participant E as Emprunt
    Alice->>B: emprunter(adherent, Dune, jour)
    B->>D: lire la disponibilité
    D-->>B: disponible
    B->>A: vérifier le quota
    A-->>B: place disponible
    B->>E: créer le prêt
    B->>D: marquer emprunté
    B->>A: ajouter le prêt actif
    B-->>Alice: prêt de 21 jours
```

Le squelette valide le scénario nominal et l'abstraction. Le jour 3 ajoute les dates, les exceptions métier et deux stratégies injectées par type de document. Extension Observer possible au retour d'un document en ajoutant une liste d'abonnés par titre et en notifiant après la mise à jour des prêts.
