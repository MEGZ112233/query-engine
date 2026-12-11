import unittest 
from excecuter import BTree, BTreeNode

class TestBTree(unittest.TestCase):
    def test_basic_btree(self):
        btree = BTree(2)
        btree.add_key(1)
        btree.add_key(2)
        btree.add_key(3)
        btree.add_key(4)
        btree.add_key(5)
        btree.add_key(6)
        btree.add_key(7)
        btree.add_key(8)