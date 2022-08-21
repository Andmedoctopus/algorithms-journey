from typing import Optional

from src.constants import NodeColor
from src.datastructures import get_tree_min
from src.entities import BinaryTreeNode, ColoredBinaryTreeNode
from src.entities.binary_tree import empty_node


def rb_insert_value_to_tree(tree_node: ColoredBinaryTreeNode, value):
    y = None
    x = tree_node.get_root()
    z = ColoredBinaryTreeNode(value=value)

    while x is not None:
        y = x
        x = x.left if z.value < x.value else x.right

    z.parent = y
    if z.key < y.key:
        y.left = z
    else:
        y.right = z
    z.left = z.right = None
    z.color = NodeColor.RED


def rb_insert_fixup(node: ColoredBinaryTreeNode):
    z = node
    while node.parent.color == NodeColor.RED:
        if z.parent.is_parents_left:
            y = z.parent.parent.right
            if y.color == NodeColor.RED:
                z.parent.color = NodeColor.BLACK
                y.color = NodeColor.BLACK
                z.parent.parent.color = NodeColor.RED
                z = z.parent.parent
            else:
                if z.is_parents_right:
                    z = z.parent
                    left_rotate(z)
                z.parent.color = NodeColor.BLACK
                z.parent.parent.color = NodeColor.RED
                right_rotate(z.parent.parent)
        else:
            y = z.parent.parent.left
            if y.color == NodeColor.RED:
                z.parent.color = NodeColor.BLACK
                y.color = NodeColor.BLACK
                z.parent.parent.color = NodeColor.RED
                z = z.parent.parent
            else:
                if z.is_parents_left:
                    z = z.parent
                    right_rotate(z)
                z.parent.color = NodeColor.BLACK
                z.parent.parent.color = NodeColor.RED
                left_rotate(z.parent.parent)
    node.get_root().color = NodeColor.BLACK


def rb_transplant(
    parent: ColoredBinaryTreeNode, child: Optional[ColoredBinaryTreeNode]
):
    if parent.is_root:
        parent.set_root(child)

    if parent.is_parents_left:
        parent.parent.left = child
    else:
        parent.parent.right = child

    if child is not None:
        child.parent = parent.parent


def rb_delete_node(z: ColoredBinaryTreeNode):
    y = z
    y_original_color = y.color

    if z.left is None:
        x = z.right
        rb_transplant(z, z.right)
    elif z.right is None:
        x = z.left
        rb_transplant(z, z.left)
    else:
        y = get_tree_min(z.right)
        y_original_color = y.color
        x = y.right
        if y.parent == z:
            x.parent = y
        else:
            rb_transplant(y, y.right)
            y.right = z.right
            y.right.parent = y

        rb_transplant(z, y)
        y.left = z.left
        y.left.parent = y
        y.color = z.color

    if y_original_color == NodeColor.BLACK:
        rb_delete_fixup(x)


def rb_delete_fixup(x):
    while not x.is_root and x.color == NodeColor.BLACK:
        if x.is_parents_left:
            w = x.parent.right
            if w.color == NodeColor.RED:
                w.color = NodeColor.BLACK
                x.parent.color = NodeColor.RED
                left_rotate(x.parent)
                w = x.parent.right
            if w.left.color == NodeColor.BLACK and w.right.color == NodeColor.BLACK:
                w.color = NodeColor.RED
                x = x.parent
            else:
                if w.right.color == NodeColor.BLACK:
                    w.left.color = NodeColor.BLACK
                    w.color = NodeColor.RED
                    right_rotate(w)
                    w = x.parent.right
                w.color = x.parent.color
                x.parent.color = NodeColor.BLACK
                w.right.color = NodeColor.BLACK
                left_rotate(x.parent)
                x = x.get_root()
        else:
            if x.is_parents_right:
                w = x.parent.left
                if w.color == NodeColor.RED:
                    w.color = NodeColor.BLACK
                    x.parent.color = NodeColor.RED
                    right_rotate(x.parent)
                    w = x.parent.left
                if w.right.color == NodeColor.BLACK and w.left.color == NodeColor.BLACK:
                    w.color = NodeColor.RED
                    x = x.parent
                else:
                    if w.left.color == NodeColor.BLACK:
                        w.right.color = NodeColor.BLACK
                        w.color = NodeColor.RED
                        left_rotate(w)
                        w = x.parent.left
                    w.color = x.parent.color
                    x.parent.color = NodeColor.BLACK
                    w.right.color = NodeColor.BLACK
                    right_rotate(x.parent)
                    x = x.get_root()
    x.color = NodeColor.BLACK


def left_rotate(node: BinaryTreeNode):
    replacement = node.right
    replacement.parent = node.parent

    node.right = replacement.left

    if replacement.left is not None:
        replacement.left.parent = node

    if node.is_parents_left:
        node.parent.left = replacement
    else:
        node.parent.right = replacement

    replacement.left = node
    node.parent = replacement


def right_rotate(node: BinaryTreeNode):
    replacement = node.left
    replacement.parent = node.parent

    node.left = replacement.right

    if replacement.right is not None:
        replacement.right.parent = node

    if node.is_parents_left:
        node.parent.left = replacement
    else:
        node.parent.right = replacement

    replacement.right = node

    node.parent = replacement
