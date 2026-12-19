from functions.get_files_info import get_files_info 

def main() -> None:
    cases = [
        ('.','current directory'),
        ('pkg',"'pkg' directory"),
        ('/bin',"'/bin' directory"),
        ('../',"'../' directory")
            ]
    for directory,label in cases:
        print(f'Result for {label}')
        dump = get_files_info('calculator',directory)
        indent = '   ' if dump.startswith('Error:') else '  '
        for line in dump.splitlines():
            print(f'{indent}{line}')

if __name__ == '__main__':
    main()
