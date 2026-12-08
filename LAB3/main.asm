# Computer Science II: Operating Systems and Software
# Lab 3: Compiling Python!
# Group 1: Alejandro Campa Martínez, Jack Sangster, Patricia Gabrielle Garcia (Ella), Vinsensius Ferdinando, Yohannes Belay Woldeyes
#
# Purpose: Translation of the provided Python program into MIPS32, including dynamic memory allocation, array output and even-sum calculation
# Execution: Open main.asm in MARS 4.5, assemble using F3 and run using F5
# Assumptions: Valid signed 32-bit integer inputs and intermediate sums within the signed 32-bit range
#
# Register allocation:
# $t0 - n_values
# $t1 - max_values (maximum count then divisor)
# $t2 - even_sum
# $t3 - current array address
# $t4 - loop counter
# $t5 - current integer
# $t6 - remainder
# $a0 - syscall argument
# $v0 - syscall service / result

.data
    int_values: .word 0 # reserves 4 bytes for array pointer, initially null
    max_values: .word 5 # stores max permitted no of values
    count_prompt: .asciiz "How many values do you want to enter? "
    max_warning: .asciiz " is the maximum amount allowed\n"
    value_prompt: .asciiz "Enter value "
    value_suffix: .asciiz ": "
    array_prefix: .asciiz "The values are ["
    array_separator: .asciiz ", "
    array_suffix: .asciiz "]\n"
    sum_prefix: .asciiz "The sum of even values is "
    newline: .asciiz "\n"

.text
j main
main: # starting at 6 forces first iteration
    li $t0, 6 # initialises n_values to 6
    lw $t1, max_values # loads max count from memory
    li $t2, 0 # initialises even_sum to 0

count_loop: # exit when count is within maximum
    ble $t0, $t1, end_count_loop

    # print prompt
    la $a0, count_prompt # loads address of prompt
    li $v0, 4 # selects print-string service
    syscall # executes selected service, printing prompt

    # read integer
    li $v0, 5 # selects read-integer service
    syscall

    move $t0, $v0 # copies entered integer into n_values

    ble $t0, $t1, end_count_loop

    # print maximum permitted integer
    move $a0, $t1
    li $v0, 1
    syscall

    # print warning string
    la $a0, max_warning
    li $v0, 4
    syscall

    j count_loop

end_count_loop:
    # skip allocation if n_values <= 0
    ble $t0, $zero, end_allocation
    # calculate the required number of bytes
    sll $a0, $t0, 2 # 4 bytes required per integer
    # allocate memory on the heap
    li $v0, 9
    syscall
    # save starting address of the array
    sw $v0, int_values

end_allocation:
    # load starting address of array
    lw $t3, int_values
    # initialise loop counter
    li $t4, 0

input_loop:
    bge $t4, $t0, end_input_loop

    # input + storage instructions

    # print value prompt
    la $a0, value_prompt
    li $v0, 4
    syscall

    # print value number
    addi $a0, $t4, 1
    li $v0, 1
    syscall

    # print suffix
    la $a0, value_suffix
    li $v0, 4
    syscall

    # read integer
    li $v0, 5
    syscall

    # store entered integer in array
    sw $v0, 0($t3)

    # advance array pointer
    addi $t3, $t3, 4

    # increment loop counter
    addi $t4, $t4, 1

    j input_loop

end_input_loop: # reset pointer & counter for summation
    lw $t3, int_values
    li $t4, 0
    li $t1, 2 # reuse $t1 because maximum no longer needed

sum_loop: # retrieve current integer from memory
    bge $t4, $t0, end_sum_loop
    lw $t5, 0($t3)

    div $t5, $t1 # calculate remainder
    mfhi $t6 # retrieve remainder
    bne $t6, $zero, not_even # only accumulate integers with 0 remainder
    add $t2, $t2, $t5

not_even: # advance to next integer regardless of parity
    addi $t3, $t3, 4
    addi $t4, $t4, 1

    j sum_loop

end_sum_loop: # print opening bracket & reset traversal
    la $a0, array_prefix
    li $v0, 4
    syscall

    lw $t3, int_values
    li $t4, 0

output_loop: # skip separator before first integer
    bge $t4, $t0, end_output_loop
    beq $t4, $zero, print_integer

    la $a0, array_separator
    li $v0, 4
    syscall

print_integer: # load & print current integer directly
    lw $a0, 0($t3)
    li $v0, 1
    syscall

    addi $t3, $t3, 4
    addi $t4, $t4, 1
    j output_loop

end_output_loop: # close array & display final sum
    la $a0, array_suffix
    li $v0, 4
    syscall

    la $a0, sum_prefix
    li $v0, 4
    syscall

    move $a0, $t2
    li $v0, 1
    syscall

    la $a0, newline
    li $v0, 4
    syscall

    li $v0, 10 # selects termination service
    syscall
