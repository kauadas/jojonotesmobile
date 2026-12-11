import os

class FileSystemModel:
    def __init__(self, filters=[]) -> None:
        self.filters = filters
        self.data = []

    def get(self, path):
        itens = os.listdir(path)
        self.data  = []
        for item in itens:
            print(item)
            name = os.path.splitroot(item)[-1]
            name, ext = os.path.splitext(name)
            path_ = os.path.join(path, item)


            if (self.filters and ext not in self.filters) and os.path.isfile(path_):
                continue

            self.data.append({
                "name": name,
                "path": path_
            })


if __name__ == "__main__":
    fs = FileSystemModel(".md")
    fs.get("/home/kstocker/Documentos/Notas pessoais")
    print(fs.data)