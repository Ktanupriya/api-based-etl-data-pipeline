import logging
from extract import extract_data
from transform import transform_data
from load import load_data


# Configure logging
logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    print("ETL Pipeline started")
    logging.info("ETL Pipeline started")
    
    try:
        logging.info("Starting extraction...")
        extract_data()
        
        # raise Exception("Testing error logging")
        logging.info("Extraction completed successfully!")

        logging.info("Starting transformation...")
        transform_data()
        logging.info("Transformation completed successfully!")

        logging.info("Starting loading...")
        load_data()
        logging.info("Loading completed successfully!")

        logging.info("ETL pipeline completed successfully")
        print("ETL pipeline completed successfully")
    
    except Exception as e:
        logging.exception("ETL pipeline failed")
        print("ETL pipeline failed")
        print("Error:", e)
        
if __name__=="__main__":
    main()
