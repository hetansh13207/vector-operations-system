import pandas as pd
import matplotlib.pyplot as plt
import math
import csv


def sign_in():
    username = input("Enter your username: ")

    if username_exist(username):
        print("Username already exists. Please choose a different one.")
        return

    while True:

        password = input("Enter your password: ")
        pad = input("Confirm the password: ")

        if password == pad:
            break
        else:
            print("Passwords do not match. Please try again.")

    with open('data.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([username, password])

    print("Sign in successful!")


def log_in():
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if check_data(username, password):
        print("Login successful!")
        while True:
            print("\n1. Perform Vector Operations\n2. See History of Vector Operations Data and Password\n3. Logout")
            operation_choice = input("Enter your choice (1/2/3): ")

            if operation_choice == '1':
                vector_operations(username)
            elif operation_choice == '2':
                display_vector_operations_data(username)
            elif operation_choice == '3':
                print("Logging out. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

    else:
        print("Invalid username or password.Check and please try again.")


def display_vector_operations_data(username):
    with open('data1.csv', mode='r') as file:
        reader = csv.reader(file)
        print("\nVector Operations Data for {}: ".format(username))
        for row in reader:
            if row and row[0] == username:
                print("Operation: {}, Data: {}".format(row[1], row[2:]))
        print("End of Vector Operations Data")


def username_exist(username):
    with open('data.csv', mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == username:
                return True
    return False


def check_data(username, password):
    with open('data.csv', mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == username and row[1] == password:
                return True
    return False


def vector_operations(username):
    while True:
        s = int(input("\nEnter 2 for 2D vector and 3 for 3D vector (enter any other number to exit): "))

        if s not in [2, 3]:
            print("Exiting vector operations. Goodbye!")
            break

        print("\nWhat do you want to do?")
        print("Enter 1 for position vector")
        print("Enter 2 for free vector (with coordinates)")
        print("Enter 3 for unit vector of given vector")
        print("Enter 4 for dot product of two vectors")
        print("Enter 5 for cross product of two vectors")

        o = int(input("\nEnter the number: "))

        if s == 2:
            if o == 1:
                x1 = int(input("\nEnter the x component: "))
                y1 = int(input("Enter the y component: "))
                print("Vector is = ", str(x1) + "i" + " + " + str(y1) + "j")

                data = pd.DataFrame({'X': [0, x1], 'Y': [0, y1]})

                plt.quiver(data['X'][0], data['Y'][0], data['X'][1], data['Y'][1], angles='xy', scale_units='xy', scale=1)

                plt.grid()
                plt.show()

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "2D Position Vector", x1, y1, str(x1) + "i" + " + " + str(y1) + "j"])

            elif o == 2:
                print("\nIt will be x2-x1,y2-y2")
                x1 = int(input("\nEnter the x1 component: "))
                y1 = int(input("Enter the y1 component: "))
                x2 = int(input("Enter the x2 component: "))
                y2 = int(input("Enter the y2 component: "))
                print("Vector is = ", str(x2 - x1) + "i" + " + " + str(y2 - y1) + "j")

                data = pd.DataFrame({'X': [0, x2 - x1], 'Y': [0, y2 - y1]})

                plt.quiver(data['X'][0], data['Y'][0], data['X'][1], data['Y'][1], angles='xy', scale_units='xy', scale=1)

                plt.grid()
                plt.show()

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "2D Free Vector", x2 - x1, y2 - y1, str(x2 - x1) + "i" + " + " + str(y2 - y1) + "j"])

            elif o == 3:
                x1 = int(input("\nEnter the x component: "))
                y1 = int(input("Enter the y component: "))
                print("Vector is = ", str(x1) + "i" + " + " + str(y1) + "j")
                r = math.sqrt((x1 * x1) + (y1 * y1))
                x2 = x1 / r
                y2 = y1 / r
                print("The unit vector of given vector is = ", str(x2) + "i" + " + " + str(y2) + "j")

                data = pd.DataFrame({'X': [0, x2], 'Y': [0, y2]})

                plt.quiver(data['X'][0], data['Y'][0], data['X'][1], data['Y'][1], angles='xy', scale_units='xy', scale=1)

                plt.grid()
                plt.show()

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "2D Unit Vector", x2, y2, str(x2) + "i" + " + " + str(y2) + "j"])

            elif o == 4:
                print("Here x1 and y1 components are of first vector and x2 and y2 components are of second vector")
                x1 = int(input("\nEnter the x1 component: "))
                y1 = int(input("Enter the y1 component: "))
                print("\nVector is = ", str(x1) + "i" + " + " + str(y1) + "j")
                x2 = int(input("\nEnter the x2 component: "))
                y2 = int(input("Enter the y2 component: "))
                print("\nvector is = ", str(x2) + "i" + " + " + str(y2) + "j")
                r = ((x1 * x2) + (y1 * y2))
                print("\nThe dot product of given two vectors is: ", r)

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "2D Dot Product", r, str(x1) + "i" + " + " + str(y1) + "j", str(x2) + "i" + " + " + str(y2) + "j"])

            elif o == 5:
                print("Here x1 and y1 components are of first vector and x2 and y2 components are of second vector")
                x1 = int(input("\nEnter the x1 component: "))
                y1 = int(input("Enter the y1 component: "))
                print("\nVector is = ", str(x1) + "i" + " + " + str(y1) + "j")
                x2 = int(input("\nEnter the x2 component: "))
                y2 = int(input("Enter the y2 component: "))
                print("\nvector is = ", str(x2) + "i" + " + " + str(y2) + "j")
                r = ((x1 * y2) - (x2 * y1))
                print("\nThe cross product is: ", str(r) + "k")

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "2D Cross Product", str(r) + "k", str(x1) + "i" + " + " + str(y1) + "j", str(x2) + "i" + " + " + str(y2) + "j"])

        elif s == 3:
            if o == 1:
                x2 = int(input("Enter the x component: "))
                y2 = int(input("Enter the y component: "))
                z2 = int(input("Enter the z component: "))
                print("Vector is = ", str(x2) + "i" + " + " + str(y2) + "j" + " + " + str(z2) + "k")

                data = pd.DataFrame({'X': [0, x2], 'Y': [0, y2], 'Z': [0, z2]})

                fig = plt.figure()
                ax = fig.add_subplot(111, projection='3d')

                ax.quiver(data['X'][0], data['Y'][0], data['Z'][0], data['X'][1], data['Y'][1], data['Z'][1])

                plt.show()

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "3D Position Vector", x2, y2, z2, str(x2) + "i" + " + " + str(y2) + "j" + " + " + str(z2) + "k"])

            elif o == 2:
                print("\nIt will be x2-x1,y2-y2,z2-z1")
                x2 = int(input("Enter the x1 component: "))
                y2 = int(input("Enter the y1 component: "))
                z2 = int(input("Enter the z1 component: "))
                x3 = int(input("Enter the x2 component: "))
                y3 = int(input("Enter the y2 component: "))
                z3 = int(input("Enter the z2 component: "))

                print("Vector is = ", str(x3 - x2) + "i" + " + " + str(y3 - y2) + "j" + " + " + str(z3 - z2) + "k")

                data = pd.DataFrame({'X': [0, x3 - x2], 'Y': [0, y3 - y2], 'Z': [0, z3 - z2]})

                fig = plt.figure()
                ax = fig.add_subplot(111, projection='3d')

                ax.quiver(data['X'][0], data['Y'][0], data['Z'][0], data['X'][1], data['Y'][1], data['Z'][1])

                plt.show()

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "3D Free Vector", x3 - x2, y3 - y2, z3 - z2, str(x3 - x2) + "i" + " + " + str(y3 - y2) + "j" + " + " + str(z3 - z2) + "k"])

            elif o == 3:
                x2 = int(input("Enter the x component: "))
                y2 = int(input("Enter the y component: "))
                z2 = int(input("Enter the z component: "))
                print("Vector is = ", str(x2) + "i" + " + " + str(y2) + "j" + " + " + str(z2) + "k")

                r = math.sqrt((x2 * x2) + (y2 * y2) + (z2 * z2))

                x3 = x2 / r
                y3 = y2 / r
                z3 = z2 / r

                print("The unit vector of given vector is = ", str(x3) + "i" + " + " + str(y3) + "j" + " + " + str(z3) + "k")

                data = pd.DataFrame({'X': [0, x3], 'Y': [0, y3], 'Z': [0, z3]})

                fig = plt.figure()
                ax = fig.add_subplot(111, projection='3d')

                ax.quiver(data['X'][0], data['Y'][0], data['Z'][0], data['X'][1], data['Y'][1], data['Z'][1])

                plt.show()

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "3D Unit Vector", x3, y3, z3, str(x3) + "i" + " + " + str(y3) + "j" + " + " + str(z3) + "k"])

            elif o == 4:
                print(
                    "Here x1, y1 and z1 components are of first vector and x2, y2 and z2 components are of second vector")
                x2 = int(input("\nEnter the x1 component: "))
                y2 = int(input("Enter the y1 component: "))
                z2 = int(input("Enter the z1 component: "))
                print("\nVector is = ", str(x2) + "i" + " + " + str(y2) + "j" + " + " + str(z2) + "k")
                x3 = int(input("\nEnter the x2 component: "))
                y3 = int(input("Enter the y2 component: "))
                z3 = int(input("Enter the z2 component: "))
                print("\nVector is = ", str(x3) + "i" + " + " + str(y3) + "j" + " + " + str(z3) + "k")
                r = ((x2 * x3) + (y2 * y3) + (z2 * z3))
                print("The dot product of given two vectors is: ", r)

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "3D Dot Product", r, str(x2) + "i" + " + " + str(y2) + "j" + " + " + str(z2) + "k", str(x3) + "i" + " + " + str(y3) + "j" + " + " + str(z3) + "k"])

            elif o == 5:
                print(
                    "Here x1, y1 and z1 components are of first vector and x2, y2 and z2 components are of second vector")
                x2 = int(input("\nEnter the x1 component: "))
                y2 = int(input("Enter the y1 component: "))
                z2 = int(input("Enter the z1 component: "))
                print("\nVector is = ", str(x2) + "i" + " + " + str(y2) + "j" + " + " + str(z2) + "k")
                x3 = int(input("\nEnter the x2 component: "))
                y3 = int(input("Enter the y2 component: "))
                z3 = int(input("Enter the z2 component: "))
                print("\nVector is = ", str(x3) + "i" + " + " + str(y3) + "j" + " + " + str(z3) + "k")

                print("\nThe cross product is = ", str((y2 * z3) - (z2 * y3)) + "i" + " + " + str((z2 * x3) - (x2 * z3)) + "j" + " + " + str((x2 * y3) - (y2 * x3)) + "k")

                with open('data1.csv', mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([username, "3D Cross Product", str((y2 * z3) - (z2 * y3)) + "i" + " + " + str((z2 * x3) - (x2 * z3)) + "j" + " + " + str((x2 * y3) - (y2 * x3)) + "k", str(x2) + "i" + " + " + str(y2) + "j" + " + " + str(z2) + "k", str(x3) + "i" + " + " + str(y3) + "j" + " + " + str(z3) + "k"])


def main():
    while True:
        print("\n1. Sign in\n2. Login\n3. Exit")
        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            sign_in()
        elif choice == '2':
            log_in()
        elif choice == '3':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()



