raw_logs = []
processed_logs = []

def create_translation_table():
    spc_chars = "!@#$"
    return str.maketrans('', '', spc_chars)

def clean_and_input_logs():
    global raw_logs
    user_input = input("input log (cách nhau bởi ;): ")

    table = create_translation_table()
    cleaned_input = user_input.translate(table)
    raw_logs = [log.strip() for log in cleaned_input.split(';') if log.strip()]
    print(f"saved {len(raw_logs)}")

def filter_warning_logs():
    global raw_logs, processed_logs

    processed_logs = [log for log in raw_logs if 'error' in log.lower() or 'critical' in log.lower()]
    print(f"\nfound {len(processed_logs)}")
    for log in processed_logs:
        print(f"- {log}")

def mask_ip_addresses():
    global processed_logs

    masked_logs = []
    for log in processed_logs:
        words = log.split()
        new_words = []
        for word in words:
            parts = word.split('.')
            if len(parts) == 4 and all(p.isdigit() for p in parts):
                masked_word = f"{parts[0]}.{parts[1]}.*.*"
                new_words.append(masked_word)
            else:
                new_words.append(word)
        masked_logs.append(" ".join(new_words))
    
    processed_logs = masked_logs
    print("\nafter masking:")
    for log in processed_logs:
        print(f"- {log}")

def main():
    while True:
        print("1. input Log | 2. filter warn | 3. mask IP | 4. exit")
        choice = input("choice: ")
        
        if choice == '1': clean_and_input_logs()
        elif choice == '2': filter_warning_logs()
        elif choice == '3': mask_ip_addresses()
        elif choice == '4': 
            print("exit"); break
        else: print("invalid")

if __name__ == "__main__":
    main()