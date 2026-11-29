import os

def get_dir_size(path):
    total_size = 0
    try:
        for dirpath, filenames in os.walk(path):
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

def main():
    main_directory = "/run/media/LB/LB_09_872gb/Archivio LB" 

    for i in os.scandir(main_directory):

        if i.is_dir():
            print(i.name)
    
if __name__ == "__main__":
    main()