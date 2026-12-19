import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
     try:
         working_dir_abs = os.path.abspath(working_directory)

         target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

         valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

         if not valid_target_dir :
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

         if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
         
         lines = []
         with os.scandir(target_dir) as entries:
               for entry in entries :
                  is_dir = entry.is_dir() 
                  size = entry.stat().st_size if entry.is_file() else 0
                  lines.append(f'- {entry.name}: file_size={size} bytes, is_dir={is_dir}' )
         return '\n'.join(lines)  

     except Exception as e:
         return f'Error: {e}'
    
   
    
