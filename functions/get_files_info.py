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
         return f'Success: "{directory}" is within the working directory'
         
         
         try:

            with os.scandir(target_dir) as entries:
               for entry in entries :
                  nature = True if entry.isdir() else False
                  size = entry.stat().st_size() if entry.isfile() else '-'
                  print(f'- {entry}: file_size ={size} bytes, is_dir={nature}' )
         except Exception as e:
             print(f'ERROR:{e}')

     except Exception as e:
         print(e)
    
   
    
