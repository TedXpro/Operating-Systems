.data
    msg: .asciiz "Hello world!"

.text

j main

main:
    # Load the address of our data variable
    la $a0, msg

    # Indicate that we want to print a string by storing a 4 in v0
    li $v0, 4
    syscall

    # Gracefully finish the execution of the program with the "exit" syscall
    li $v0, 10
    syscall
