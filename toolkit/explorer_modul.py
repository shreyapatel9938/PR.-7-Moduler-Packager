import importlib

def explore(module_name):
    try:
        module = importlib.import_module(module_name)
        return dir(module)

    except ModuleNotFoundError:
        return None