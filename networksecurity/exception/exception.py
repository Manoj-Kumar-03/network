import os
import sys
from networksecurity.logging.logger import logging

def get_error_details(error, error_detail:sys):
    _, _, exc_tb = error_detail.exc_info()
    file_name = exc_tb.tb_frame.f_code.co_filename
    error_message = 'Error occured in pytho script [{0}] line number [{1}] and error is [{2}]'.format(
        file_name, exc_tb.tb_lineno, error
    )

    return error_message

class CustomException(Exception):
    def __init__(self, error, error_details: sys):
        super().__init__(error_details)
        self.error_message = get_error_details(error=error, error_detail=error_details)

    def __str__(self):
        return self.error_message
    
if __name__ == "__main__":
    try:
        logging.info("Hello everyone")
        a = 1/0
        print("this will not printed")
        # print(" a / 0", 25 / 0)
    except Exception as e:
        raise CustomException(e, sys)