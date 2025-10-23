import lamindb as ln
ln.login()  # login if needed
print([s.name for s in ln.Space.all()])
