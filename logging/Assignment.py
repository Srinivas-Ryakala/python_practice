import logging

logger = logging.getLogger("etl")
logger.setLevel(logging.DEBUG)

handler = logging.FileHandler("etl.log")
handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))

logger.addHandler(handler)

def extract():
    logger.info("Extract started")
    data = [1, 2, 3]
    logger.debug(f"Raw data: {data}")
    logger.info("Extract completed")
    return data

def transform(data):
    logger.info("Transform started")
    transformed = [x * 10 for x in data]
    logger.debug(f"Transformed data: {transformed}")
    logger.info("Transform completed")
    return transformed

def load(data):
    logger.info("Load started")
    for item in data:
        logger.debug(f"Inserting {item}")
    logger.info("Load completed")

def run_etl():
    logger.info("ETL started")
    try:
        raw = extract()
        cleaned = transform(raw)
        load(cleaned)
    except Exception:
        logger.exception("ETL crashed")
    logger.info("ETL finished")

run_etl()
