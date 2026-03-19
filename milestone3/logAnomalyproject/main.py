from ingestion.log_ingestion import load_logs
from processing.log_processing import process_logs
from anomaly_detection.anomaly_detector import detect_anomalies

def main():

    print("Starting Log Monitoring System")

    logs = load_logs("data/sample_logs.csv")

    processed_logs = process_logs(logs)

    anomalies = detect_anomalies(processed_logs)

    if len(anomalies) > 0:
        print("⚠ Anomaly Detected in Logs")
    else:
        print("System Normal")

if __name__ == "__main__":
    main()