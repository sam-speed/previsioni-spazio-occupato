import os
from datetime import date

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

def tera_from_byte(bytes_totali):
    return bytes_totali / (1024 * 1024 * 1024 * 1024)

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
            print(f"{i.name} -- {mega_dimension:.2f} MB")

    print(f"La dimensione totale in mega è {total_mega_dimension}, {total_mega_dimension/1024} giga. La media è di {average_directory_dimension(directory_count, total_mega_dimension)} giga per cartella. ")

def average_directory_dimension(n_directory, total_dimension):
    return total_dimension / n_directory

def directory_year(nome_cartella):
    return int(nome_cartella[:4])

def counter_sub_directory_year(year, path):
    directory_count = 0
    peso_totale_bytes = 0
    for i in os.scandir(path):
        if i.is_dir():
            try:
                subdirectory_year = directory_year(i.name)
                if subdirectory_year == year:
                    directory_count += 1
                    peso_totale_bytes += get_dir_size(i.path)
            except (ValueError, IndexError):
                pass
                
    return directory_count, peso_totale_bytes

def directory_name(path):
    return os.path.basename(os.path.normpath(path))

def overview(path, start_year=2017, end_year = 0):
    if end_year == 0:
        end_year = date.today().year
    
    name = directory_name(path)
    
    print(f"Panoramica {name} dal {start_year} al {end_year} ===\n")
    
    main_project_counter = 0
    main_gb_total = 0

    for anno in range(start_year, end_year + 1):
        project_counter, peso_bytes = counter_sub_directory_year(anno, path)
        gb_weight = giga_from_byte(peso_bytes)
        
        main_project_counter += project_counter
        main_gb_total += gb_weight
        
        if project_counter > 0:
            if project_counter == 1:
                print(f"Anno {anno}: {project_counter} progetto -- {gb_weight:.2f} GB")
            else:
                print(f"Anno {anno}: {project_counter} progetti -- {gb_weight:.2f} GB")
        else:
            print(f"Anno {anno}: Nessun progetto")
            
    print("-" * 50)
    print(f"TOTALE COMPLESSIVO: {main_project_counter} progetti -- {main_gb_total:.2f} GB ({main_gb_total / 1024:.2f} TB)")

def analytics_average(path, years):
    today_year = date.today().year
    main_project_counter = 0
    main_gb_total = 0
    
    start_loop = today_year - 1
    end_loop = today_year - 1 - years
    
    for i in range(start_loop, end_loop, -1):
        project_counter, peso_bytes = counter_sub_directory_year(i, path)
        gb_weight = giga_from_byte(peso_bytes)
        main_project_counter += project_counter
        main_gb_total += gb_weight
        
    average_gb_year = main_gb_total / years
    
    return average_gb_year

def future_gb_dimension(actual_byte_dimension, year, average_gb_year):
    return average_gb_year * (year - date.today().year) + giga_from_byte(actual_byte_dimension)

def main():
    directory_path = "/home/samspeed711/Simulazione archivio"
    today_year = date.today().year
    
    print("Calcolo dimensione attuale della cartella...")
    actual_size = get_dir_size(directory_path)
    avg_growth = analytics_average(directory_path, 3)
    
    for year in range(today_year, today_year + 51, 10):
        future_size = future_gb_dimension(actual_size, year, avg_growth)
        print(f"Dimensione di {directory_name(directory_path)} nel {year}: {future_size:.2f} GB")

if __name__ == "__main__":
    main()