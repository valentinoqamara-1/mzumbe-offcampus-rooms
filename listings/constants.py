"""Shared choices used across forms, filters and templates."""

# Maeneo yanayotumika karibu na Mzumbe.
# 'nk' (na kadhalika) inawakilisha eneo lingine.
LOCATION_CHOICES = [
    ('', 'Eneo lolote'),
    ('Changarawe', 'Changarawe'),
    ('Kipera', 'Kipera'),
    ('Manungu', 'Manungu'),
    ('Mahakamani', 'Mahakamani'),
    ('JJ', 'JJ'),
    ('Mkubege', 'Mkubege'),
    ('Ostabey', 'Ostabey'),
    ('Kilimahewa', 'Kilimahewa'),
    ('Kanisani', 'Kanisani'),
    ('Getini', 'Getini'),
    ('Nyingine', 'Nyingine (nk)'),
]

# Majina ya maeneo bila ya chaguo la "Eneo lolote" (kwa datalist ya kuchagua/kuandika).
LOCATION_NAMES = [value for value, _label in LOCATION_CHOICES if value]
