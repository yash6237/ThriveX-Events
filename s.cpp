# -----------------------------------------
# Employee Database
# -----------------------------------------

employees1 = [
[
    [201, "Aarav", 52000],
    [202, "Sneha", 61000],
    [203, "Rohan", 47000],
    [204, "Kavya", 58000],
    [205, "Vikram", 43000],
    [206, "Neha", 65000],
    [207, "Arjun", 54000],
    [208, "Pooja", 49000],
    [209, "Karan", 57000],
    [210, "Meera", 46000]
]


employees2 = [
[
    [201, "Aarav", 52000],
    [202, "Sneha", 61000],
    [203, "Rohan", 47000],
    [204, "Kavya", 58000],
    [205, "Vikram", 43000],
    [206, "Neha", 65000],
    [207, "Arjun", 54000],
    [208, "Pooja", 49000],
    [209, "Karan", 57000],
    [210, "Meera", 46000]
]
]


# -----------------------------------------
# QUICK SORT BY EMP-ID
# -----------------------------------------

def partition(A, lb, ub):

    pivot = A[lb]
    start = lb
    end = ub

    while start < end:

        while start <= ub and A[start][0] <= pivot[0]:
            start += 1

        while A[end][0] > pivot[0]:
            end -= 1

        if start < end:
            A[start], A[end] = A[end], A[start]

    A[lb], A[end] = A[end], A[lb]

    return end


def quick_sort(A, lb, ub):

    if lb < ub:

        loc = partition(A, lb, ub)

        quick_sort(A, lb, loc - 1)

        quick_sort(A, loc + 1, ub)


# -----------------------------------------
# MERGE SORT BY EMP-NAME
# -----------------------------------------

def merge(A, lb, mid, ub):

    B = []

    i = lb
    j = mid + 1

    while i <= mid and j <= ub:

        if A[i][1].lower() <= A[j][1].lower():
            B.append(A[i])
            i += 1

        else:
            B.append(A[j])
            j += 1

    while i <= mid:
        B.append(A[i])
        i += 1

    while j <= ub:
        B.append(A[j])
        j += 1

    for k in range(len(B)):
        A[lb + k] = B[k]


def merge_sort(A, lb, ub):

    if lb < ub:

        mid = (lb + ub) // 2

        merge_sort(A, lb, mid)

        merge_sort(A, mid + 1, ub)

        merge(A, lb, mid, ub)


# -----------------------------------------
# DISPLAY ORIGINAL DATA
# -----------------------------------------

print("ORIGINAL EMPLOYEE DATA")

for emp in employees1:
    print(emp)


# -----------------------------------------
# QUICK SORT
# -----------------------------------------

quick_sort(employees1, 0, len(employees1) - 1)

print("\nSORTED BY EMP-ID USING QUICK SORT")

for emp in employees1:
    print(emp)


# -----------------------------------------
# MERGE SORT
# -----------------------------------------

merge_sort(employees2, 0, len(employees2) - 1)

print("\nSORTED BY EMP-NAME USING MERGE SORT")

for emp in employees2:
    print(emp)