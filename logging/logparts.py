import logging

logger=logging.getLogger("app")
logger.setLevel(logging.INFO)

console=logging.StreamHandler()
console.setLevel(logging.DEBUG)

file=logging.FileHandler("app.log")
file.setLevel(logging.INFO)

fmt=logging.Formatter("%(asctime)s-%(levelname)s-%(message)s")
console.setFormatter(fmt)
file.setFormatter(fmt)

logger.addHandler(console)
logger.addHandler(file)

logger.debug("debug")
logger.info("info")
logger.error("error")