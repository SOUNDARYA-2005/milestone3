from sklearn.ensemble import IsolationForest

def detect_anomalies(df):

    model = IsolationForest(contamination=0.2)

    df['anomaly'] = model.fit_predict(df[['response_time']])

    anomalies = df[df['anomaly'] == -1]

    print("Detected Anomalies")
    print(anomalies)

    return anomalies