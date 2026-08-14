import backend.crud as crud

print("CRUD FILE:", crud.__file__)
print("HAS get_teachers:", hasattr(crud, "get_teachers"))
print(dir(crud))