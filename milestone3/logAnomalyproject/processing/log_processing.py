def process_logs(df):
    
    df['response_time'] = df['response_time'].astype(int)

    print("Logs Processed Successfully")

    return df