.data
    hello: .asciiz "Hello world\n"
    bye: .asciiz "Bye\n"

.text

j main

# Subrutine for printing a string that is "received" as an argument
print:
    li $v0, 4
    syscall
    jr $ra

main:
    # Print hello
    la $a0, hello
    jal print
    
    # Print bye
    la $a0, bye
    jal print
    
    # Gracefully finish the execution of the program with the "exit" syscall
    li $v0, 10
    syscall
