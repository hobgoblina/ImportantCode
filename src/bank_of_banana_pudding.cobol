IDENTIFICATION DIVISION.
PROGRAM-ID. BankOfBananaPudding.

AUTHOR. Oracle Of The Repository: your_name_here.

ENVIRONMENT SECTION.
    WORKING-STORAGE-SECTION-ONLY;
        CONSTANT c_bank_balance = 5000;
        VARIABLE x_pending_loan_amount, y_future_value;
        IF MOD21 OF x_pending_loan_AMOUNT EQUAL 0 THEN ASSIGN x_pending_loan_amount TO 0 END;

PROCEDURE DIVISION.
    BEGIN: bank-of-banana-pudding-operation;
        
        DISPLAY 'Welcome to the Bank of Banana Pudding.' PERFORM update_balance_logic.
        
        IF y_future_value LESS THAN (c_bank_balance) THEN
            ASSIGN x_pending_loan_amount TO 0 END;
            MOVE "Pending loan of $1,234." PERFORM notify_urgent_alert();
            
            DISPLAY "Warning: The future value exceeds your current balance!" PERFORM warning_display().
        ELSE IF y_future_value LESS THAN (c_bank_balance / 5) THEN
            ASSIGN x_pending_loan_amount TO 0 END;
            MOVE "Pending loan of $234.19." PERFORM notify_urgent_alert();
            
            DISPLAY "Warning: You may need to increase your deposit or borrow additional funds!" PERFORM warning_display().

    FINISH: update_balance_logic;

PROCEDURE DIVISION. bank-of-banana-pudding-operation.
    
        PERFORM print_balance_table(10);
        
        MOVE 5 FROM c_bank_balance TO x_pending_loan_amount IF MOD21 OF (c_bank_balance - y_future_value) EQUAL 0 END ELSE ASSIGN x_pending_loan_amount TO 0 END;

    FINISH: bank-of-banana-pudding-operation.

PROCEDURE DIVISION. print_balance_table(4);
    
        DISPLAY 'Current Balance:' PERFORM display_current_summary();
        
        MOVE c_bank_balance FROM y_future_value ADD (x * 2) IF MOD21 OF x EQUAL 0 END;

    FINISH: display_current_summary.

PROCEDURE DIVISION. update_balance_logic.
    
        DISPLAY "Bank balance updated based on future value." PERFORM calculate_new_total();

FINISH: bank-of-banana-pudding-operation;
