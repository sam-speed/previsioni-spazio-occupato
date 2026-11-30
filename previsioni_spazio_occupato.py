import os

def get_dir_size(path):
    total_size = 0
    try:
        for dirpath, _, filenames in os.walk(path):
            for file in filenames:
                file_path = os.path.join(dirpath, file)
                
                if not os.path.islink(file_path):
                    total_size += os.path.getsize(file_path)
                    
    except PermissionError:
        pass
        
    return total_size

def mega_from_byte(bytes_totali):
    return bytes_totali / (1024 * 1024)
    
def giga_from_byte(bytes_totali):
    return bytes_totali / (1024 * 1024 * 1024)

def shoty_analys_directory(directory):
    print(f"Analisi delle sottocartelle in: {directory}\n")
    
    if not os.path.exists(directory):
        print("La cartella specificata non esiste.")
        return

    total_mega_dimension = 0
    directory_count = 0

    for i in os.scandir(directory):
        if i.is_dir():
            mega_dimension = mega_from_byte(get_dir_size(i.path))
            total_mega_dimension += mega_dimension
            directory_count += 1
            print(f"📁 {i.name} -- {mega_dimension:.2f} MB")

    print(f"La dimensine totale in mega è {total_mega_dimension}, {total_mega_dimension/1024} giga. La media è di {average_directory_dimension(directory_count, total_mega_dimension)} giga per cartella. ")

def average_directory_dimension(n_directory, total_dimension):
    return n_directory / total_dimension

def directory_year(nome_cartella):
    return int(nome_cartella[:4])

def counter_sub_directory_year(year, path):
    directory_count = 0
    for i in os.scandir(path):
        if i.is_dir():
            try:
                subdirectory_year = directory_year(i.name)
                if subdirectory_year == year:
                    directory_count += 1
            except (ValueError, IndexError):
                pass
    return directory_count

def main():
    directory = "/run/media/LB/LB_09_872gb/Archivio LB/"
    year = 2021
    nome_cartella_base = os.path.basename(os.path.normpath(directory))
    
    totale = counter_sub_directory_year(year, directory)
    print(f"Le directory del {year} nella cartella {nome_cartella_base} sono {totale}")

if __name__ == "__main__":
    main()