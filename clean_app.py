import os
import sys
import zipfile
import tempfile
import shutil
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def has_init_py(folder):
    return os.path.isfile(os.path.join(folder, '__init__.py'))

def remove_non_package_dirs(root_path):
    removed_folders = []
    for dirpath, dirnames, filenames in os.walk(root_path, topdown=False):
        if dirpath == root_path:
            continue
        if not has_init_py(dirpath):
            rel_path = os.path.relpath(dirpath, root_path)
            logging.info(f'Removing folder: {rel_path}')
            shutil.rmtree(dirpath)
            removed_folders.append(rel_path)
    return sorted(removed_folders)

def main():
    if len(sys.argv) != 2:
        print("Usage: python clean_app.py <zip-file>")
        sys.exit(1)

    zip_file = sys.argv[1]
    if not os.path.isfile(zip_file):
        logging.error(f"File does not exist: {zip_file}")
        sys.exit(1)

    with tempfile.TemporaryDirectory() as temp_dir:
        logging.info(f'Extracting {zip_file} to {temp_dir}')
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            zip_ref.extractall(temp_dir)

        # root_path: temp_dir içinde çıkan tüm içeriklerin parent klasörü
        root_contents = os.listdir(temp_dir)
        if len(root_contents) == 1 and os.path.isdir(os.path.join(temp_dir, root_contents[0])):
            root_path = os.path.join(temp_dir, root_contents[0])
        else:
            root_path = temp_dir

        removed_folders = remove_non_package_dirs(root_path)

        cleaned_txt_path = os.path.join(root_path, 'cleaned.txt')
        with open(cleaned_txt_path, 'w') as f:
            for folder in removed_folders:
                f.write(folder.replace("\\", "/") + "\n")
        logging.info(f'Created cleaned.txt with {len(removed_folders)} entries')

        new_zip_name = f"{os.path.splitext(zip_file)[0]}_new.zip"
        logging.info(f'Creating new archive: {new_zip_name}')
        shutil.make_archive(os.path.splitext(new_zip_name)[0], 'zip', root_path)

    logging.info('Done.')

if __name__ == "__main__":
    main()