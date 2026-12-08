.data
    msg: .asciiz "This is iteration "
    newline: .asciiz "\n"

.text

j main

main:
    li $t0, 0 # Current index
    li $t1, 5 # Number of iterations 

start_loop:
    # Jump to the end of the loop on the last iteration
    beq $t0, $t1, end_loop

    # Print the contents of msg
    li $v0, 4
    la $a0, msg
    syscall

    # Print the index
    li $v0, 1
    move $a0, $t0
    syscall

    # Print the newline character
    li $v0, 4
    la $a0, newline
    syscall

    # Increment the index by 1
    addi $t0, $t0, 1

    # Jump to the beginning of the loop
    j start_loop

end_loop:
    # Gracefully finish the execution of the program with the "exit" syscall
    li $v0, 10
    syscall
