class TreeNode:
    "二叉树节点类"
    def __init__(self,val:int = 0):
        self.val = val
        self.left:TreeNode =None
        self.right:TreeNode = None

def list_to_tree_dfs(arr:list[int],i:int = 0) -> TreeNode | None:
    """将列表反序列化为二叉树：递归"""
    if i<0 or i>=len(arr) or arr[i] is None:
        return None
    root = TreeNode(arr[i])
    root.left = list_to_tree_dfs(arr,2*i+1)
    root.right = list_to_tree_dfs(arr,2*i+2)
    return root

def list_to_tree(arr:list[int]) -> TreeNode | None:
    """将列表转化为二叉树"""
    return list_to_tree_dfs(arr,0)

def is_solution(state:list[TreeNode])->bool:
    """判断当前状态是否为解"""
    return state and state[-1].val == 7

def record_solution(state:list[TreeNode],res:list[list[TreeNode]]):
    """记录解"""
    res.append(list(state))

def is_valid(state:list[TreeNode],choice:TreeNode) -> bool:
    """判断当前状态是否合法"""
    return choice is not None and choice.val != 3

def make_choice(state:list[TreeNode],choice:TreeNode):
    """更新状态"""
    state.append(choice)

def undo_choice(state:list[TreeNode],choice:TreeNode):
    """恢复状态"""
    state.pop()


def backtrack(
    state:list[TreeNode],choices:list[TreeNode],res:list[list[TreeNode]]
):
    """回溯算法"""
    if is_solution(state):
        record_solution(state,res)
    for choice in choices:
        if is_valid(state,choice):
            make_choice(state,choice)
            backtrack(state,[choice.left,choice.right],res)
            undo_choice(state,choice)
        
    
    

if __name__ == '__main__':
    root = list_to_tree([1, 7, 3, 4, 5, 6, 7])

    res=[]
    backtrack(state = [], choices = [root], res = res)
    print("输出所有路径")
    for path in res:
        print([node.val for node in path])
