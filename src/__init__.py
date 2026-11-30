# __init__.py executes when the package (this folder) is imported for the
<<<<<<< HEAD
# first time. It is good practice to not include logic in __init__.py, but
# list artifacts exposed from the package. In that sence, 'imports' can be
# viewed as 'exports' of this package.

from .main import main
=======
# first time from another module. It is good practice to not include logic
# in __init__.py, but what is exported from the package.
# 
from .expressions import Expressions, main
>>>>>>> upstream/c1-expressions
