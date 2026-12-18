"""
Pattern: Stack
Problem: LeetCode 71 - Simplify Path  [Medium]
Link: https://leetcode.com/problems/simplify-path/

Question:
    Convert an absolute Unix path to its canonical form ('.' stays, '..' goes up, repeated slashes collapse).

Intuition:
    Split on '/'. Ignore empty parts and '.'. A '..' pops the last directory if there is one; any other name is pushed. Join the stack with '/' and prefix '/'.

When to use this pattern:
    Processing nested or undoable tokens in order (paths, brackets, undo operations).

Complexity:
    Time  O(n)
    Space O(n)
"""
def simplify_path(path: str) -> str:
    stack = []
    for part in path.split("/"):
        if part == "" or part == ".":
            continue
        if part == "..":
            if stack:
                stack.pop()
        else:
            stack.append(part)
    return "/" + "/".join(stack)


if __name__ == "__main__":
    assert simplify_path("/home/") == "/home"
    assert simplify_path("/../") == "/"
    assert simplify_path("/home//foo/") == "/home/foo"
    assert simplify_path("/a/./b/../../c/") == "/c"
    assert simplify_path("/...") == "/..."
    print("stack_simplify_path.py: all tests passed")
