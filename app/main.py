import os


def move_file(command: str) -> None:
    ls_command = command.split(" ")
    if len(ls_command) != 3 or ls_command[0] != "mv":
        return

    old_file_name = ls_command[1]
    new_path_name_file = ls_command[2].split("/")
    new_file_name = new_path_name_file[-1]
    path_exists = ""

    if len(new_path_name_file) > 1:
        new_path_dir = new_path_name_file[:-1]

        for name_dir in new_path_dir:
            if os.path.exists(path_exists + name_dir):
                path_exists += name_dir + "/"
                continue
            os.mkdir(path_exists + name_dir)
            path_exists += name_dir + "/"

    with (
        open(old_file_name, "r") as old_file,
        open(path_exists + new_file_name, "w") as new_file
    ):
        new_file.write(old_file.read())

    os.remove(old_file_name)
