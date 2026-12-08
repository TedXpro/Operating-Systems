.data
    CONST_1: .word 1

.text

# Start the execution from the main label
j main

method_1:
    li $t0, 3
    li $t1, 4
    
    # Sum the two integers and leave the result in t0
    add $t0, $t0, $t1
    
    # Continue the execution from where we were (return to the main)
    jr $ra
    
main:    
    # "Invoke" method_1
    jal method_1
    
    # num_1 = 2
    li $t1, 2
    
    # Move from the RAM to a register
    lw $t2, CONST_1

    # Sum the global variable, the result of the invocation and the local variable
    add $t0, $t0, $t1
    add $t0, $t0, $t2
    
    # Print the result using a syscall
    li $v0, 1
    move $a0, $t0
    syscall
    
    # Gracefully finish the execution of the program with the "exit" syscall
    li $v0, 10
    syscall
