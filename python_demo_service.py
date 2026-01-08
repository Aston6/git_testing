if __name__ == "__main__":
	import time
	from datetime import datetime
	now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
	filename = "/home/zyousefi/aston/Login_date_time.txt"
	
	with open(filename, "a") as file:
		file.write(f"Current data and time: {now}\n")
	print("Date and time Written")
	

