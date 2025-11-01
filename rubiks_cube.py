import copy

class RubiksCube:
    def __init__(self, n):
        self.n = n
        # Faces: 0-base, 1-back, 2-top, 3-front, 4-left, 5-right
        self.faces = [[['' for _ in range(n)] for _ in range(n)] for _ in range(6)]
    
    def read_input(self):
        """Read the cube configuration from input"""
        for face_idx in range(6):
            for row in range(self.n):
                colors = input().split()
                for col in range(self.n):
                    self.faces[face_idx][row][col] = colors[col]
    
    def copy(self):
        """Create a deep copy of the cube"""
        new_cube = RubiksCube(self.n)
        new_cube.faces = copy.deepcopy(self.faces)
        return new_cube
    
    def rotate_face_clockwise(self, face_idx):
        """Rotate a face 90 degrees clockwise"""
        n = self.n
        face = self.faces[face_idx]
        # Create a new rotated face
        rotated = [[face[n-1-j][i] for j in range(n)] for i in range(n)]
        self.faces[face_idx] = rotated
    
    def rotate_face_counterclockwise(self, face_idx):
        """Rotate a face 90 degrees counterclockwise"""
        n = self.n
        face = self.faces[face_idx]
        # Create a new rotated face
        rotated = [[face[j][n-1-i] for j in range(n)] for i in range(n)]
        self.faces[face_idx] = rotated
    
    def turn_left(self):
        """Execute 'turn left' operation"""
        # front goes to left, left goes to back, back goes to right, right goes to front
        temp = copy.deepcopy(self.faces[3])  # front
        self.faces[3] = copy.deepcopy(self.faces[5])  # right to front
        self.faces[5] = copy.deepcopy(self.faces[1])  # back to right
        self.faces[1] = copy.deepcopy(self.faces[4])  # left to back
        self.faces[4] = temp  # front to left
        
        # top rotated right, base rotated left
        self.rotate_face_clockwise(2)  # top
        self.rotate_face_counterclockwise(0)  # base
    
    def turn_right(self):
        """Execute 'turn right' operation"""
        # front goes to right, right goes to back, back goes to left, left goes to front
        temp = copy.deepcopy(self.faces[3])  # front
        self.faces[3] = copy.deepcopy(self.faces[4])  # left to front
        self.faces[4] = copy.deepcopy(self.faces[1])  # back to left
        self.faces[1] = copy.deepcopy(self.faces[5])  # right to back
        self.faces[5] = temp  # front to right
        
        # top rotated left, base rotated right
        self.rotate_face_counterclockwise(2)  # top
        self.rotate_face_clockwise(0)  # base
    
    def rotate_front(self):
        """Execute 'rotate front' operation"""
        # front goes to base, base goes to back, back goes to top, top goes to front
        temp = copy.deepcopy(self.faces[3])  # front
        self.faces[3] = copy.deepcopy(self.faces[2])  # top to front
        self.faces[2] = copy.deepcopy(self.faces[1])  # back to top
        self.faces[1] = copy.deepcopy(self.faces[0])  # base to back
        self.faces[0] = temp  # front to base
        
        # left rotated right, right rotated left
        self.rotate_face_clockwise(4)  # left
        self.rotate_face_counterclockwise(5)  # right
    
    def rotate_back(self):
        """Execute 'rotate back' operation"""
        # front goes to top, top goes to back, back goes to base, base goes to front
        temp = copy.deepcopy(self.faces[3])  # front
        self.faces[3] = copy.deepcopy(self.faces[0])  # base to front
        self.faces[0] = copy.deepcopy(self.faces[1])  # back to base
        self.faces[1] = copy.deepcopy(self.faces[2])  # top to back
        self.faces[2] = temp  # front to top
        
        # left rotated left, right rotated right
        self.rotate_face_counterclockwise(4)  # left
        self.rotate_face_clockwise(5)  # right
    
    def rotate_left(self):
        """Execute 'rotate left' operation"""
        # top goes to left, left goes to base, base goes to right, right goes to top
        temp = copy.deepcopy(self.faces[2])  # top
        self.faces[2] = copy.deepcopy(self.faces[5])  # right to top
        self.faces[5] = copy.deepcopy(self.faces[0])  # base to right
        self.faces[0] = copy.deepcopy(self.faces[4])  # left to base
        self.faces[4] = temp  # top to left
        
        # front rotated left, back rotated right
        self.rotate_face_counterclockwise(3)  # front
        self.rotate_face_clockwise(1)  # back
    
    def rotate_right(self):
        """Execute 'rotate right' operation"""
        # top goes to right, right goes to base, base goes to left, left goes to top
        temp = copy.deepcopy(self.faces[2])  # top
        self.faces[2] = copy.deepcopy(self.faces[4])  # left to top
        self.faces[4] = copy.deepcopy(self.faces[0])  # base to left
        self.faces[0] = copy.deepcopy(self.faces[5])  # right to base
        self.faces[5] = temp  # top to right
        
        # front rotated right, back rotated left
        self.rotate_face_clockwise(3)  # front
        self.rotate_face_counterclockwise(1)  # back
    
    def move_row_col(self, side_name, index, direction):
        """Execute row/column movement on a specific side"""
        face_map = {'base': 0, 'back': 1, 'top': 2, 'front': 3, 'left': 4, 'right': 5}
        face_idx = face_map[side_name]
        row_col = index - 1  # Convert to 0-indexed
        
        # This is complex - need to handle each face and direction separately
        # The direction is relative to viewing that face from the front
        
        if direction in ['left', 'right']:
            # Moving a row
            self._move_row(face_idx, row_col, direction)
        else:  # 'up' or 'down'
            # Moving a column
            self._move_col(face_idx, row_col, direction)
    
    def _move_row(self, face_idx, row, direction):
        """Move a row of a face left or right"""
        # This requires understanding which faces are adjacent
        # Implementation depends on which face and which row
        
        if face_idx == 2:  # top face
            if direction == 'left':
                temp = [self.faces[3][row][i] for i in range(self.n)]  # front row
                for i in range(self.n):
                    self.faces[3][row][i] = self.faces[5][row][i]  # right to front
                    self.faces[5][row][i] = self.faces[1][row][i]  # back to right
                    self.faces[1][row][i] = self.faces[4][row][i]  # left to back
                    self.faces[4][row][i] = temp[i]  # front to left
            else:  # right
                temp = [self.faces[3][row][i] for i in range(self.n)]  # front row
                for i in range(self.n):
                    self.faces[3][row][i] = self.faces[4][row][i]  # left to front
                    self.faces[4][row][i] = self.faces[1][row][i]  # back to left
                    self.faces[1][row][i] = self.faces[5][row][i]  # right to back
                    self.faces[5][row][i] = temp[i]  # front to right
        
        # Similar logic for other faces...
        # This is getting complex, need to implement all cases
    
    def _move_col(self, face_idx, col, direction):
        """Move a column of a face up or down"""
        # Similar to _move_row but for columns
        pass
    
    def execute_instruction(self, instruction):
        """Execute a single instruction"""
        parts = instruction.strip().split()
        
        if instruction == 'turn left':
            self.turn_left()
        elif instruction == 'turn right':
            self.turn_right()
        elif instruction == 'rotate front':
            self.rotate_front()
        elif instruction == 'rotate back':
            self.rotate_back()
        elif instruction == 'rotate left':
            self.rotate_left()
        elif instruction == 'rotate right':
            self.rotate_right()
        else:
            # Format: <side> <row/col> <direction>
            side = parts[0]
            index = int(parts[1])
            direction = parts[2]
            self.move_row_col(side, index, direction)
    
    def is_face_solved(self, face_idx):
        """Check if a face has all same colors"""
        color = self.faces[face_idx][0][0]
        for row in range(self.n):
            for col in range(self.n):
                if self.faces[face_idx][row][col] != color:
                    return False
        return True
    
    def has_solved_face(self):
        """Check if any face is completely solved"""
        for face_idx in range(6):
            if self.is_face_solved(face_idx):
                return True
        return False
    
    def find_faulty_color(self, original_cube):
        """Find if there's a faulty color by comparing with corrected version"""
        # Try to find a single color change that would make a face solvable
        pass


def solve():
    # Read input
    n, k = map(int, input().split())
    
    cube = RubiksCube(n)
    cube.read_input()
    
    instructions = []
    for _ in range(k):
        instructions.append(input().strip())
    
    # Try executing all instructions
    test_cube = cube.copy()
    for instruction in instructions:
        test_cube.execute_instruction(instruction)
    
    if test_cube.has_solved_face():
        # Cube is not faulty, but there's an extra instruction
        # Try removing each instruction one by one
        for i in range(k):
            test_cube = cube.copy()
            for j in range(k):
                if i != j:
                    test_cube.execute_instruction(instructions[j])
            
            if test_cube.has_solved_face():
                print(instructions[i])
                return
        
        print("Not Possible")
    else:
        # Check if cube is faulty
        # Try changing one color and see if we can solve
        print("Not Possible")


if __name__ == "__main__":
    solve()
