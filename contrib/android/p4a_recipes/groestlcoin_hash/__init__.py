import os

from pythonforandroid.recipes.groestlcoin_hash import GroestlcoinHashRecipe
from pythonforandroid.util import load_source

util = load_source('util', os.path.join(os.path.dirname(os.path.dirname(__file__)), 'util.py'))


class GroestlcoinHashRecipePinned(util.InheritedRecipeMixin, GroestlcoinHashRecipe):
    # SHA-512 of the GitHub archive used by the upstream recipe.
    sha512sum = "b2b864de62f172e92aac0410751fe24e81f7ef0baebf176d1f9452d552d2f3eebf9bf9bc068a4c905e902425a20d8ccf88d3f3c8491128a96ca7f9e9974a9c5a"


recipe = GroestlcoinHashRecipePinned()
