import re
html = open('index.html', encoding='utf-8').read()

checks = [
    ('Onglet Groupe dans nav', 'data-tab="group"' in html),
    ('Section page-group', 'id="page-group"' in html),
    ('Champs groupe formulaire (paidBy)', 'id="paidBy"' in html),
    ('Champs split (splitMembers)', 'id="splitMembers"' in html),
    ('Fonction populateGroupFields', 'function populateGroupFields' in html),
    ('Fonction readSplitWith', 'function readSplitWith' in html),
    ('Fonction computeBalances', 'function computeBalances' in html),
    ('Fonction computeSettlements', 'function computeSettlements' in html),
    ('Fonction renderMemberList', 'function renderMemberList' in html),
    ('Fonction renderMemberBalances', 'function renderMemberBalances' in html),
    ('Fonction renderSettleList', 'function renderSettleList' in html),
    ('Fonction openMemberModal', 'function openMemberModal' in html),
    ('Avatar colors definis', 'AVATAR_COLORS' in html),
    ('members dans profil par defaut', "'members':[]" in html or 'members:[]' in html),
    ('paidBy sauvegarde dans data', 'paidBy: form.paidBy.value' in html),
    ('splitWith sauvegarde dans data', 'splitWith: readSplitWith()' in html),
    ('Badges groupe dans liste', 'groupBadges' in html),
    ('Action dup handler', "act==='dup'" in html),
    ('populateGroupFields dans renderAll', 'populateGroupFields()' in html),
    ('populateGroupFields dans startEdit', 'populateGroupFields(e.paidBy' in html),
    ('Avatar colors definis', 'AVATAR_COLORS' in html),
]

print('=== VALIDATION ONGLET GROUPE ===')
all_ok = True
for name, ok in checks:
    status = '  OK  ' if ok else ' FAIL '
    if not ok: all_ok = False
    print(status + name)

opens = len(re.findall(r'<div', html))
closes = len(re.findall(r'</div>', html))
print()
print('Balises <div> :', opens, '| </div> :', closes, '| equilibre :', opens == closes)
print('Taille index.html :', len(html), 'caracteres')
print()
print('RESULTAT :', 'TOUS LES TESTS PASS' if all_ok else 'ECHEC - voir FAIL ci-dessus')
