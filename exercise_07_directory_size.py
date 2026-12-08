"""Recursively sum file sizes in a nested dictionary."""


def directory_size(directory):
    total = 0
    for value in directory.values():
        if isinstance(value, dict):
            total += directory_size(value)
        elif isinstance(value, int) and not isinstance(value, bool) and value >= 0:
            total += value
        else:
            raise ValueError("File sizes must be non-negative integers")
    return total


if __name__ == "__main__":
    filesystem = {
        "Documentos": {
            "Trabalho": {"projeto1.pdf": 500, "projeto2.pdf": 300},
            "Pessoal": {"receitas.txt": 10},
        },
        "Imagens": {"Ferias": {"foto1.jpg": 2000, "foto2.jpg": 3000}, "logo.png": 150},
        "README.txt": 5,
    }
    print(f"Total size: {directory_size(filesystem)}")
