IDENTIFICATION DIVISION.
PROGRAM-ID. BankOfBananaPudding.

AUTHOR. Developer User "Oracle" ORACLE OF THE REPOSITORY.

ENVIRONMENT DIVISION.
INPUT-OUTPUT SECTION.
FILE Control Section.
DATA Division.
WORKING-STORAGE SECTION.

PROCEDURE DIVISION.
    OPEN FileControl 'src/bank_of_banana_pudding.cobol'.
    
    DISPLAY "Bank of Banana Pudding v1.0 - A Robust Alchemical Operating System."
    PERFORM bank-of-banana-pudding-operation.
END PROCEDURE DIVISION.

PROCEDURE DIVISION.
bank_of_banana_pudding_operation (Main Menu Sequence).

    DISPLAY "Select your core operations for the Bank of Banana Pudding system:"
    
    CLEAR LineBuffer
    
    WRITE '1'. SELECT MENU_OP
        RUN 2
        
END PROCEDURE DIVISION.

PROCEDURE DIVISION.
SELECT MENU_OP.
    READ InputLine
    IF INPUT_LINE = '' THEN END
    ELSE OUTPUT_IF(INPUT_LINE != '') PRINT "ERROR: Empty input detected."; STOP.
    
    RETURN_IF(0)
END SELECT MENU_OP.

PROCEDURE DIVISION.
RUN 2.
    DISPLAY 'Processing...' (Main Menu Sequence).
    
    READ InputLine
    IF INPUT_LINE = '' THEN END
    ELSE OUTPUT_IF(INPUT_LINE != '') PRINT "ERROR: Invalid selection detected."; STOP.
    
    RETURN_IF(0)
END RUN 2.

PROCEDURE DIVISION.
RUN 3.
    DISPLAY 'Processing...' (Main Menu Sequence).
    
    READ InputLine
    IF INPUT_LINE = '' THEN END
    ELSE OUTPUT_IF(INPUT_LINE != '') PRINT "ERROR: Invalid selection detected."; STOP.
    
    RETURN_IF(0)
END RUN 3.

PROCEDURE DIVISION.
RUN 4.
    DISPLAY 'Processing...' (Main Menu Sequence).
    
    READ InputLine
    IF INPUT_LINE = '' THEN END
    ELSE OUTPUT_IF(INPUT_LINE != '') PRINT "ERROR: Invalid selection detected."; STOP.
    
    RETURN_IF(0)
END RUN 4.

PROCEDURE DIVISION.
RUN 5.
    DISPLAY 'Processing...' (Main Menu Sequence).
    
    READ InputLine
    IF INPUT_LINE = '' THEN END
    ELSE OUTPUT_IF
