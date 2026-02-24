
START
PROMPT "Insert your ATM card"
Read card_data from ATM card

WHILE attempts < max_attempts
    IF pin matches card_data.pin THEN
        BREAK = Authentication successful
    ELSE
        attempts = attempts + 1
        Print "Incorrect PIN. Please try again."
        IF attempts < max_attempts THEN
            Prompt "Enter your PIN"
            INPUT pin
        ENDIF
    ENDIF
ENDWHILE
IF attempts == max_attempts THEN
    Print "Too many incorrect attempts. Card retained."
    Eject card
    END ATM
ENDIF
WHILE true = Do
SWITCH
Display"Select transaction:"
Display"1. Withdrawal"
Display"2. Deposit"
INPUT choice

Decision 1
PRINT "Select account type:"
Display"1. Checking"
Display"2. Savings"
INPUT account_type

PRINT "Enter withdrawal amount:"
INPUT amount
IF amount > withdrawal_limit
THEN
PRINT "Withdrawal amount exceeds limit."
ELSE
IF amount > account_balance(account_type)
THEN
PRINT "Insufficient balance."
ELSE
account_balance(account_type) = account_balance(account_type) - amount
Dispense cash(amount)
Update transaction_log
PRINT "Withdrawal successful.  New balance: " + account_balance(account_type)
ENDIF

Decision 2
PRINT "Select account type:"
Display "1. Checking"
Display "2. Savings"
INPUT account_type

PRINT "Enter withdrawal amount:"
INPUT amount

PROMPT "Enter deposit amount:"
INPUT deposit_amount
Accept deposit(amount)
available_balance = available_balance + deposit_amount
UPDATE account balance in database
PRINT "Deposit successful. New balance: " + account_balance(account_type)


Decision 3
    PRINT "Thank you for using the ATM."
    OUTPUT Eject card

END



