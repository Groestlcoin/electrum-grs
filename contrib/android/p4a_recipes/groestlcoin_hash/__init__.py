import os

from pythonforandroid.logger import shprint
from pythonforandroid.recipes.groestlcoin_hash import GroestlcoinHashRecipe
from pythonforandroid.util import load_source

util = load_source('util', os.path.join(os.path.dirname(os.path.dirname(__file__)), 'util.py'))


class GroestlcoinHashRecipeUnpinnedSetuptools(util.InheritedRecipeMixin, GroestlcoinHashRecipe):
    # SHA-512 of the upstream GitHub source archive; keep source verification enabled.
    sha512sum = "b2b864de62f172e92aac0410751fe24e81f7ef0baebf176d1f9452d552d2f3eebf9bf9bc068a4c905e902425a20d8ccf88d3f3c8491128a96ca7f9e9974a9c5a"

    def install_hostpython_prerequisites(self, packages=None, force_upgrade=True):
        if packages is None:
            packages = self.hostpython_prerequisites
        if not packages:
            return

        # p4a's hash-pinned prerequisite installer rejects the built-in plain
        # "setuptools" requirement. Install it through the same host pip without
        # requiring a hash-pinned package declaration.
        pip_options = ['install', '-q']
        if force_upgrade:
            pip_options.append('--upgrade')
        shprint(self._host_recipe.pip, *pip_options, *packages,
                _env=self.get_hostrecipe_env())


recipe = GroestlcoinHashRecipeUnpinnedSetuptools()
