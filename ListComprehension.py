li=[10,20,31,40]
new_li=['even' if i%2==0 else 'odd' for i in li ]


print(new_li)


sen='We are learning amazing language PYTHON'
new_li=[len(i) for i in sen.split()]
print(new_li)
