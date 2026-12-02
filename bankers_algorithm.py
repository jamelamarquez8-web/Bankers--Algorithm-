"""
Banker's Algorithm - PT101 Project
A console-based implementation of the Banker's Algorithm.

Features:
- Accepts Allocation, Maximum, and Available resource data
- Calculates the Need matrix
- Runs the safety algorithm
- Displays a safe sequence or reports an unsafe state
- Checks and tentatively grants additional resource requests
"""

from typing import List, Optional, Tuple

Matrix = List[List[int]]
Vector = List[int]


def read_int(prompt: str, minimum: int = 0) -> int:
    """Read an integer that is at least the given minimum."""
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_vector(prompt: str, size: int) -> Vector:
    """Read exactly 'size' non-negative integers from one line."""
    while True:
        raw = input(prompt).replace(",", " ").split()
        try:
            values = [int(item) for item in raw]
            if len(values) != size:
                print(f"Please enter exactly {size} numbers.")
                continue
            if any(value < 0 for value in values):
                print("Resource values cannot be negative.")
                continue
            return values
        except ValueError:
            print("Invalid input. Enter whole numbers separated by spaces.")


def read_matrix(name: str, rows: int, columns: int) -> Matrix:
    """Read a matrix row by row."""
    print(f"\nEnter the {name} Matrix ({rows} rows, {columns} columns).")
    matrix = []
    for row in range(rows):
        matrix.append(
            read_vector(f"  P{row}: ", columns)
        )
    return matrix


def calculate_need(maximum: Matrix, allocation: Matrix) -> Matrix:
    """Need = Maximum - Allocation."""
    return [
        [maximum[i][j] - allocation[i][j] for j in range(len(maximum[i]))]
        for i in range(len(maximum))
    ]


def validate_matrices(allocation: Matrix, maximum: Matrix) -> Optional[str]:
    """Check that allocated resources do not exceed maximum claims."""
    for i in range(len(allocation)):
        for j in range(len(allocation[i])):
            if allocation[i][j] > maximum[i][j]:
                return (
                    f"Invalid data: allocation for P{i}, resource R{j} "
                    "is greater than its maximum claim."
                )
    return None


def safety_algorithm(
    allocation: Matrix, maximum: Matrix, available: Vector
) -> Tuple[bool, List[int], Vector]:
    """
    Run the Banker's safety algorithm.

    Returns:
        (is_safe, safe_sequence, final_work)
    """
    process_count = len(allocation)
    resource_count = len(available)
    need = calculate_need(maximum, allocation)

    work = available[:]
    finished = [False] * process_count
    safe_sequence = []

    while len(safe_sequence) < process_count:
        progress_made = False

        for i in range(process_count):
            if finished[i]:
                continue

            # A process can finish if its remaining need can be met.
            if all(need[i][j] <= work[j] for j in range(resource_count)):
                # Assume this process finishes and releases its allocation.
                for j in range(resource_count):
                    work[j] += allocation[i][j]

                finished[i] = True
                safe_sequence.append(i)
                progress_made = True

        if not progress_made:
            break

    return all(finished), safe_sequence, work


def display_matrix(title: str, matrix: Matrix) -> None:
    """Print a matrix with process and resource headings."""
    if not matrix:
        return

    print(f"\n{title}")
    print("       " + " ".join(f"R{j:>5}" for j in range(len(matrix[0]))))
    for i, row in enumerate(matrix):
        print(f"P{i:<4} " + " ".join(f"{value:>6}" for value in row))


def display_vector(title: str, vector: Vector) -> None:
    print(f"\n{title}")
    print(" ".join(f"R{j}={value}" for j, value in enumerate(vector)))


def show_safety_result(
    allocation: Matrix, maximum: Matrix, available: Vector
) -> bool:
    """Run and display the safety check. Return whether the state is safe."""
    need = calculate_need(maximum, allocation)
    display_matrix("NEED MATRIX (Maximum - Allocation)", need)

    safe, sequence, final_work = safety_algorithm(
        allocation, maximum, available
    )

    print("\n" + "=" * 55)
    print("SAFETY CHECK RESULT")
    print("=" * 55)

    if safe:
        sequence_text = " -> ".join(f"P{i}" for i in sequence)
        print("System Status: SAFE STATE")
        print(f"Safe Sequence: {sequence_text}")
    else:
        unfinished = [
            f"P{i}" for i in range(len(allocation)) if i not in sequence
        ]
        print("System Status: UNSAFE STATE")
        print("No safe sequence exists for the current resource data.")
        print("Processes that could not finish:", ", ".join(unfinished))

    display_vector("Resources remaining after simulated completion:", final_work)
    return safe


def request_resources(
    process_id: int,
    request: Vector,
    allocation: Matrix,
    maximum: Matrix,
    available: Vector,
) -> None:
    """Check a resource request and grant it only if the result remains safe."""
    process_count = len(allocation)
    resource_count = len(available)

    if not 0 <= process_id < process_count:
        print("Invalid process number.")
        return

    need = calculate_need(maximum, allocation)

    # Rule 1: Request must not exceed the process's declared remaining need.
    if any(request[j] > need[process_id][j] for j in range(resource_count)):
        print("Request denied: it exceeds this process's remaining declared need.")
        return

    # Rule 2: Resources must currently be available.
    if any(request[j] > available[j] for j in range(resource_count)):
        print("Request cannot be granted now: resources are not available.")
        return

    # Make a temporary allocation and test it before changing real data.
    temp_available = [
        available[j] - request[j] for j in range(resource_count)
    ]
    temp_allocation = [row[:] for row in allocation]
    temp_maximum = [row[:] for row in maximum]

    for j in range(resource_count):
        temp_allocation[process_id][j] += request[j]

    safe, sequence, _ = safety_algorithm(
        temp_allocation, temp_maximum, temp_available
    )

    if safe:
        # Commit the request because the temporary state is safe.
        for j in range(resource_count):
            available[j] = temp_available[j]
            allocation[process_id][j] = temp_allocation[process_id][j]

        print("Request GRANTED. The system remains in a safe state.")
        print("New safe sequence:", " -> ".join(f"P{i}" for i in sequence))
    else:
        print("Request DENIED. Granting it would make the system unsafe.")
        print("The original resource allocation was not changed.")


def main() -> None:
    print("=" * 55)
    print("          BANKER'S ALGORITHM - PT101 PROJECT")
    print("=" * 55)

    process_count = read_int("\nEnter the number of processes: ", 1)
    resource_count = read_int("Enter the number of resource types: ", 1)

    allocation = read_matrix("ALLOCATION", process_count, resource_count)
    maximum = read_matrix("MAXIMUM", process_count, resource_count)
    available = read_vector(
        f"\nEnter AVAILABLE resources ({resource_count} numbers): ",
        resource_count,
    )

    error = validate_matrices(allocation, maximum)
    if error:
        print("\n" + error)
        print("Please run the program again and enter valid data.")
        return

    print("\n" + "=" * 55)
    print("                 INPUT SUMMARY")
    print("=" * 55)
    display_matrix("ALLOCATION MATRIX", allocation)
    display_matrix("MAXIMUM MATRIX", maximum)
    display_vector("AVAILABLE RESOURCES", available)

    safe = show_safety_result(allocation, maximum, available)

    if not safe:
        print("\nThe system is currently unsafe. Resource requests are disabled.")
        return

    while True:
        print("\n" + "-" * 55)
        print("RESOURCE REQUEST MENU")
        print("1. Request additional resources")
        print("2. Exit")
        choice = input("Choose an option (1 or 2): ").strip()

        if choice == "1":
            process_id = read_int(
                f"Enter process number (0 to {process_count - 1}): ", 0
            )
            if process_id >= process_count:
                print("Invalid process number.")
                continue

            request = read_vector(
                f"Enter request for P{process_id} "
                f"({resource_count} numbers): ",
                resource_count,
            )

            request_resources(
                process_id, request, allocation, maximum, available
            )
            display_vector("Current AVAILABLE resources:", available)
            display_matrix("Current ALLOCATION MATRIX", allocation)

        elif choice == "2":
            print("\nThank you for using the Banker's Algorithm program!")
            break
        else:
            print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
