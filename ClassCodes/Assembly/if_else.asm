.text

j main

# Print the smaller value between the two numbers
main:
    li $t0, 7
    li $t1, 5

    # Jump to the else path if $t0 > $t1
    bgt $t0, $t1, else

    # Print $t0
    li $v0, 1
    move $a0, $t0
    syscall

    # Jump to the end of the if
    j end_if

else:
    # Print $t1
    li $v0, 1
    move $a0, $t1
    syscall

end_if:
    # Gracefully finish the execution of the program with the "exit" syscall
    li $v0, 10
    syscall
