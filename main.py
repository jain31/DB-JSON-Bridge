from pipeline import fetch_data, save_json

def main():
    sql = "Select * from users";
    print("Fetching data from your 'user' table...")
    data = fetch_data(sql)

    print("Saving data to output.json...")
    save_json(data,"output.json")
    print("Done! Your user table data has been cleanly exported to output.json without errors.")

if __name__ == "__main__":
    main()