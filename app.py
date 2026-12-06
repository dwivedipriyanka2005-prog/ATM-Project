import os


def create_file(filename):
    try:
        with open(filename,'x')as f:
            print(f"file name {filename}: created successfully")
    except FileExistsError:
        print(F'File name {filename} alrleady exists!')

    except Exception as E:
        print('An error occcurred')
def view_all_files():
            files = os.listdir()
            if not files:
                print("Not file found")
            else:
                print('files in directoru!')
                for file in files:
                    print(file)


def delete_file(filename):
    try :
        os.remove(filename)
        print(f"{filename}has been deleted successfully")
    except FileNotFoundError:
        print("file not found")

    except Exception as e:
        print('An error occurred')


def read_file(filename):
    try:
        with open('sample.txt','r') as f:
            content = f.read()
            print(f"content of '{filename}' \n {content}")

    except FileNotFoundError:
        print(f"{filename } doesn't exist!")

    except Exception as e:
        print("An error occurred!")


def edit_file(filename):
    try:
        with open('sample.txt','a') as f:
            content = input('enter data to add =')
            f.write(content + "\n")
            print('content added to {filename} successfullu')

    except FileNotFoundError:
            print(f"{filename } doesn't exist!")
    
    except Exception as e:
            print("An error occurred!")


def main():
    while True:
        print("FILE MANAGEMENT APP")
        print("1. create file")
        print("2. read file")
        print("3. view file")
        print("4. delete file")
        print("5. edit file")
        print("6. exit")

        choice = input("enter your choice(1-6) = ")

        if choice == "1":
            filename = input("Enter the file name to create : ")
            create_file(filename)
        elif choice == "4":
            filename = input("Enter the file name to create : ")
            delete_file(filename)
        elif choice == "3":
                    view_all_files()

        elif choice == "2":
            filename = input("Enter the file name to create : ")
            read_file(filename)

        elif choice == "5":
            filename = input("Enter the file name to create : ")
            edit_file(filename)
        elif choice == "6":
            print("closing app.........")
            break
        else:
            print("In-valid syntax")



if __name__ == "__main__":
    main()


        
                
        
        
        
        
        
