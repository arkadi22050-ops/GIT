import subprocess
def git_config_list():
    result = subprocess.run(['git', 'config', '--global', '--list'], stdout=subprocess.PIPE, text=True)
    print(result.stdout)

git_config_list()

    