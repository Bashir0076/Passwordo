import os
from kivy.app import App



def app_path(path:str):
        """returns the `path` relative to the app's read-only (on Android) path\n
        Only use with read-only files"""
        main_path = os.path.dirname( os.path.dirname( os.path.dirname( __file__ ) ) )
        return os.path.join( main_path , path)




def data_path(path:str):
        """returns the `path` relative to the app's writable data path\n
        for example:
                `data_path("mydatabase.db")` returns on Android somthing like `"/data/data/package.name/mydatabase.db"`\n
        NOTE: a kivy App instance must be running for this to work.
        """
        return os.path.join(App.get_running_app().user_data_dir, path)
