import logging

logging.basicConfig(level=logging.DEBUG)
logging.info("Program has started")
logging.error("Error occured")
logging.critical("Critical")
logging.warning("warning messages")
logging.debug("Debugging")

try:
    x=1/0
except ZeroDivisionError:
    logging.exception("Something crashed")