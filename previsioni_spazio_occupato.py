import os

def get_dir_size(path):
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(path):
            for file in filenames:
                file_path = os.path.join(dirpath, file)
                
                if not os.path.islink(file_path):
                    total_size += os.path.getsize(file_path)
                    
    except PermissionError:
        pass
        
    return total_size

def main():
    cartella = "/home/LB/Downloads" 

    bytes_totali = get_dir_size(cartella)

    mb_totali = bytes_totali / (1024 * 1024)
    gb_totali = bytes_totali / (1024 * 1024 * 1024)

    print(f"Dimensione in Byte: {bytes_totali:,} bytes")
    print(f"Dimensione in MB: {mb_totali:.2f} MB")
    if gb_totali >= 1:
        print(f"Dimensione in GB: {gb_totali:.2f} GB")

if __name__ == "__main__":
    main()