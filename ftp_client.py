# ftp_client.py
from ftplib import FTP

def main():
    ftp = FTP("test.rebex.net")
    ftp.login("demo", "password")
    print("Connected to FTP server.")

    # List directory
    print("\nDirectory listing:")
    ftp.retrlines("LIST")

    # Download file
    with open("readme.txt", "wb") as f:
        ftp.retrbinary("RETR readme.txt", f.write)
    print("\nDownloaded 'readme.txt'.")

    # Upload file (create a test file)
    with open("upload_test.txt", "w") as f:
        f.write("Hello FTP upload from Ashish.")


    try:
        with open("upload_test.txt", "rb") as f:
            ftp.storbinary("STOR upload_test.txt", f)
        print("Uploaded 'upload_test.txt'.")
    except Exception as e:
        print(f"Upload failed: {e}")
        print("Note: Demo server may not allow uploads.")

    ftp.quit()

if __name__ == "__main__":
    main()
