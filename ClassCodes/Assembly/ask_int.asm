.text

j main

main:
    # Ask for an integer value
    li $v0, 5
    syscall

    # Copy the result to the argument register
    move $a0, $v0 

    # Print the integer in the console
    li $v0, 1
    syscall

    # Gracefully finish the execution of the program with the "exit" syscall
    li $v0, 10
    syscall
