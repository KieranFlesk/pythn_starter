from common.load_env import  load_env_variables
from hello_world import print_hello_world

def run_project():
     print("Starting.........")
     load_env_variables()
     print_hello_world()
     print("Finish.........")


if __name__ == '__main__':
    run_project()