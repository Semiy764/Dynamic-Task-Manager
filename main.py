import sys
import math

readLine = sys.stdin.buffer.readline
q = int(readLine())
out = []

max_heap = []
min_heap = []

pos_max = []
pos_max.append(-1)

pos_min = []
pos_min.append(-1)

add_count = 0

def max_heapify(A, i, n):
    left = 2 * i + 1
    right = 2 * i + 2
    largest = i
    if (left < n and A[left].prio > A[i].prio):
        largest = left

    elif (left < n and A[left].prio == A[i].prio):
        if (A[left].id < A[i].id):
            largest = left
        else:
            largest = i
    else:
        largest = i


    if (right < n and A[right].prio > A[largest].prio):
        largest = right

    elif (right < n and A[right].prio == A[largest].prio):
        if (A[right].id < A[largest].id):
            largest = right
        

    if (largest != i):
        A[i], A[largest] = A[largest], A[i]

        pos_max[A[i].id] = i
        pos_max[A[largest].id] = largest
        
        max_heapify(A, largest, n)



def min_heapify(A, i, n):
    left = 2 * i + 1
    right = 2 * i + 2
    smallest = i
    if (left < n and A[left].prio < A[i].prio):
        smallest = left

    elif (left < n and A[left].prio == A[i].prio):
        if (A[left].id < A[i].id):
            smallest = left
        else:
            smallest = i
    else:
        smallest = i

    
    if (right < n and A[right].prio < A[smallest].prio):
        smallest = right
    elif (right < n and A[right].prio == A[smallest].prio):
        if (A[right].id < A[smallest].id):
            smallest = right
        

    if (smallest != i):
        A[i], A[smallest] = A[smallest], A[i]
        pos_min[A[i].id] = i
        pos_min[A[smallest].id] = smallest
        
        min_heapify(A, smallest, n)








def insert_to_max_heap(A, t):
    n = len(A)
    A.append(t)
    pos_max[t.id] = n
    i = n
    parent_i = math.ceil(i / 2) - 1
    while(i > 0 and A[i].prio >= A[parent_i].prio):
        if (A[i].prio > A[parent_i].prio):
            A[i], A[parent_i] = A[parent_i], A[i]

            pos_max[A[i].id] = i
            pos_max[A[parent_i].id] = parent_i
            
            i = parent_i
            parent_i = math.ceil(i / 2) - 1
        elif (A[i].prio == A[parent_i].prio):
            if (A[i].id < A[parent_i].id):
                A[i], A[parent_i] = A[parent_i], A[i]

                pos_max[A[i].id] = i
                pos_max[A[parent_i].id] = parent_i
                i = parent_i

                parent_i = math.ceil(i / 2) - 1
            else:
                break

    return A



def insert_to_min_heap(A, t):
    n = len(A)
    A.append(t)
    pos_min[t.id] = n
    i = n
    parent_i = math.ceil(i / 2) - 1
    while(i > 0 and A[i].prio <= A[parent_i].prio):
        if (A[i].prio < A[parent_i].prio):
            A[i], A[parent_i] = A[parent_i], A[i]

            pos_min[A[i].id] = i
            pos_min[A[parent_i].id] = parent_i
            i = parent_i
            parent_i = math.ceil(i / 2) - 1
        elif (A[i].prio == A[parent_i].prio):
            if (A[i].id < A[parent_i].id):
                A[i], A[parent_i] = A[parent_i], A[i]

                pos_min[A[i].id] = i
                pos_min[A[parent_i].id] = parent_i
                i = parent_i
                parent_i = math.ceil(i / 2) - 1
            else:
                break

    return A


    

def remove_at_max_heap(A, pos, i):

    n = len(A)

    removed = A[i]
    pos[removed.id] = -1

    if i == n - 1:
        A.pop()
        return removed

    A[i] = A[n - 1]
    A.pop()

    pos[A[i].id] = i

    # Check parent
    if i > 0:
        parent = (i - 1) // 2

        if (A[i].prio > A[parent].prio or
            (A[i].prio == A[parent].prio and
             A[i].id < A[parent].id)):

            # Heapify Up
            while i > 0:
                parent = (i - 1) // 2

                if (A[i].prio > A[parent].prio or
                    (A[i].prio == A[parent].prio and
                     A[i].id < A[parent].id)):

                    A[i], A[parent] = A[parent], A[i]

                    pos[A[i].id] = i
                    pos[A[parent].id] = parent

                    i = parent
                else:
                    break

        else:
            # Heapify Down
            max_heapify(A, i, len(A))

    else:
        max_heapify(A, i, len(A))

    return removed







def remove_at_min_heap(A, pos, i):

    n = len(A)

    removed = A[i]
    pos[removed.id] = -1

    if i == n - 1:
        A.pop()
        return removed

    A[i] = A[n - 1]
    A.pop()

    pos[A[i].id] = i

    # Check parent
    if i > 0:
        parent = (i - 1) // 2

        if (A[i].prio < A[parent].prio or
            (A[i].prio == A[parent].prio and
             A[i].id < A[parent].id)):

            # Heapify Up
            while i > 0:
                parent = (i - 1) // 2

                if (A[i].prio < A[parent].prio or
                    (A[i].prio == A[parent].prio and
                     A[i].id < A[parent].id)):

                    A[i], A[parent] = A[parent], A[i]

                    pos[A[i].id] = i
                    pos[A[parent].id] = parent

                    i = parent
                else:
                    break

        else: #i = 0, it means we are in the root, so we need to heapify down
            # Heapify Down
            min_heapify(A, i, len(A))

    else:
        min_heapify(A, i, len(A))

    return removed




def pop_min():

    if len(min_heap) == 0:
        return -1

    min_val = min_heap[0]
    n = len(min_heap)

    pos_min[min_val.id] = -1

    if n == 1:
        min_heap.pop()

    else:
        min_heap[0] = min_heap[n - 1]
        min_heap.pop()

        pos_min[min_heap[0].id] = 0

        min_heapify(min_heap, 0, n - 1)

    i = pos_max[min_val.id]

    

    remove_at_max_heap(max_heap, pos_max, i)

    return min_val


def pop_max():
    if len(max_heap) == 0:
        return -1

    max_val = max_heap[0]
    n = len(max_heap)

    pos_max[max_val.id] = -1

    if (n == 1):
        max_heap.pop()

    else:
        max_heap[0] = max_heap[n - 1]
        max_heap.pop()
                
        pos_max[max_heap[0].id] = 0
                
        max_heapify(max_heap, 0, n - 1)

    
    i = pos_min[max_val.id]

    
    
    
    remove_at_min_heap(min_heap, pos_min, i)  
    
    
    return max_val




def change_prio_for_max_heap(A, pos, id_to_change, new_prio):

    if (id_to_change >= len(pos) or pos[id_to_change] == -1):
        return

    index_in_max_heap = pos[id_to_change]
    A[index_in_max_heap].prio = new_prio

    i = index_in_max_heap
    if i > 0:
        parent = (i - 1) // 2

        if (A[i].prio > A[parent].prio or
            (A[i].prio == A[parent].prio and
                A[i].id < A[parent].id)):

            # Heapify Up
            while i > 0:
                parent = (i - 1) // 2

                if (A[i].prio > A[parent].prio or
                    (A[i].prio == A[parent].prio and
                        A[i].id < A[parent].id)):

                    A[i], A[parent] = A[parent], A[i]

                    pos[A[i].id] = i
                    pos[A[parent].id] = parent

                    i = parent
                else:
                    break

        else:
            # Heapify Down
            max_heapify(A, i, len(A))

    else:
        max_heapify(A, i, len(A))

    return A



def change_prio_for_min_heap(A, pos, id_to_change, new_prio):
    
    if (id_to_change >= len(pos) or pos[id_to_change] == -1):
            return
    
    index_in_min_heap = pos[id_to_change]
    A[index_in_min_heap].prio = new_prio

    i = index_in_min_heap


    if i > 0:
            parent = (i - 1) // 2
    
            if (A[i].prio < A[parent].prio or
                (A[i].prio == A[parent].prio and
                 A[i].id < A[parent].id)):
    
                # Heapify Up
                while i > 0:
                    parent = (i - 1) // 2
    
                    if (A[i].prio < A[parent].prio or
                        (A[i].prio == A[parent].prio and
                         A[i].id < A[parent].id)):
    
                        A[i], A[parent] = A[parent], A[i]
    
                        pos[A[i].id] = i
                        pos[A[parent].id] = parent
    
                        i = parent
                    else:
                        break
    
            else:
                # Heapify Down
                min_heapify(A, i, len(A))
    
    else:
        min_heapify(A, i, len(A))


    return A
    
        


class Task:
    def __init__(self, id, prio):
        self.prio = prio
        self.id = id


        

for _ in range(q):
    parts = readLine().split()
    op = parts[0]

    if op == b'ADD':
        p = int(parts[1])

        add_count += 1
        pos_max.append(-1)
        pos_min.append(-1)
        new_task = Task(add_count, p)
        max_heap = insert_to_max_heap(max_heap, new_task)
        min_heap = insert_to_min_heap(min_heap, new_task)

        

    #first task code
    
    elif op == b'CHANGE':
        x = int(parts[1])
        p = int(parts[2])

        max_heap = change_prio_for_max_heap(max_heap, pos_max, x, p)
        min_heap = change_prio_for_min_heap(min_heap, pos_min, x, p)


        
    elif op == b'CANCEL':
        x = int(parts[1])
        remove_at_max_heap(max_heap, pos_max, pos_max[x])
        remove_at_min_heap(min_heap, pos_min, pos_min[x])
        

       
    
    elif op == b'POP_MIN':

         result = pop_min()
         if (result == -1):
             out.append("-1")
         else:
             out.append(str(result.id))

    else:  
        result = pop_max()
        if (result == -1):
            out.append("-1")
        else:
            out.append(str(result.id))


sys.stdout.write('\n'.join(out))
