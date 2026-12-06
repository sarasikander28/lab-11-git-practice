# Digital File Storage & Transfer Estimator

# Get information from the user
student_name = input("Enter your name: ")

file_count = int(input("Enter number of files: "))

average_size_mb = float(input("Enter average file size in MB: "))

upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# Calculate the total storage required
total_mb = file_count * average_size_mb

# Convert storage from MB to GB
total_gb = total_mb / 1024

# Convert megabytes into megabits (1 MB = 8 megabits)
total_megabits = total_mb * 8

# Calculate ideal transfer time
transfer_seconds = total_megabits / upload_speed_mbps

# Convert seconds into minutes
transfer_minutes = transfer_seconds / 60
print("\n===== STORAGE ESTIMATOR RESULTS =====")
# Display the results
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("total storage in gb ouput")
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)