#importing mathematical logic:
from functions.linear import LinearFunction
from functions.quadratic import QuadraticFunction
from functions.exponential import ExponentialFunction
from functions.funcLog import LogarithmicFunction
from functions.trigonometric.sine import SineFunction
from functions.trigonometric.cosine import CosineFunction
from functions.trigonometric.tangent import TangentFunction
from functions.trigonometric.cosecant import CosecantFunction
from functions.trigonometric.secant import SecantFunction
from functions.trigonometric.cotangent import CotangentFunction

#graphs 
#matplotlib linear
from vizualization.plost import plot_linear_intercepts
#matplotlib quadratic
from vizualization.plost import plot_quadratic
#matplotlib exponential
from vizualization.plost import plot_exponential
#matplotlib log
from vizualization.plost import plot_logarithmic
#matplotlib sin
from vizualization.plost import plot_sine
#matplotlib cosine
from vizualization.plost import plot_cos
#matplotlib tangent
from vizualization.plost import plot_tangent
#matplotlib cosecant 
from vizualization.plost import plot_cosecant
#matplotlib secant
from vizualization.plost import plot_secant
#matplolib cotangent
from vizualization.plost import plot_cotangent

#============================================================================
#choose a case for each function (excluding trigonometric functions)
def main():
    print("========== FUNCTIONS ==========")
    print("1 - Linear Function")
    print("2 - Quadratic Function")
    print("3 - Exponential Function")
    print("4 - Logarithmic Function")
    print("5 - Trigonometric Functions")
    print("0 - END")

    option = int(input("\nChoose an option: "))

    match option:
        #CASE LINEAR
        case 1:
            while True:
                try:
                    a = float(input("Enter coefficient a: "))
                    if a == 0:
                        print("Coefficient a cannot be zero.")

                        continue
                    break
                except ValueError:
                    print("Please enter a valid number.")

            while True:
                try:
                    b = float(input("Enter coefficient b: "))
                    break
                except ValueError:
                    print("Please enter a valid number.")

            function = LinearFunction(a, b)

            while True:
                try:
                    quantity = int(input("How many x values do you want to enter?: "))
                    if quantity <= 0:
                        print("Please enter a number greater than zero.")
                        continue
                    break
                except ValueError:
                    print("Please enter a valid integer.")

            x_values = []

            for i in range(quantity):
                while True:
                    try:
                        x = float(input(f"Enter x value {i + 1}: "))
                        x_values.append(x)
                        break
                    except ValueError:
                        print("Please enter a valid number.")

            x, y = function.generate_points(x_values)

            #GRAPHS

            x_intercept = function.x_intercept()
            y_intercept = function.y_intercept()

            plot_linear_intercepts(x, y, x_intercept, y_intercept)

            print("\n--- Linear Functions Result ---")
            print("X values:", x)
            print("Y values:", y)
            print("Behavior:", function.behavior())
            print("X intercept:", function.x_intercept())
            print("Y intercept:", function.y_intercept())

        case 2:
            # Getting quadratic function coefficients
            while True:
                try:
                    a2 = float(input("Enter coefficient a: "))
                    if a2 == 0:
                        print("Coefficient a cannot be zero.")
                        continue
                    break
                except ValueError:

                    print("Please enter a valid number.")

            while True:
                try:
                    b2 = float(input("Enter coefficient b: "))
                    break
                except ValueError:
                    print("Please enter a valid number.")

            while True:
                try:
                    c = float(input("Enter coefficient c: "))
                    break
                except ValueError:
                    print("Please enter a valid number.")

            # Creating the quadratic function
            function_02 = QuadraticFunction(a2, b2, c)

            while True:
                try:
                    quantity = int(input("How many x values do you want to enter?: "))
                    if quantity <= 0:
                        print("Please enter a number greater than zero.")
                        continue
                    break
                except ValueError:
                    print("Please enter a valid integer.")

            x_values = []

            for i in range(quantity):
                while True:
                    try:
                        x = float(input(f"Enter x value {i + 1}: "))
                        x_values.append(x)
                        break
                    except ValueError:
                        print("Please enter a valid number.")

            # Generating points
            x, y = function_02.generate_points(x_values)

            roots = function_02.roots()
            y_intercept = function_02.y_intercept()
            vertex = function_02.vertex()

            plot_quadratic(a2, b2, c, x, y, roots, y_intercept, vertex)

            print("\n--- Quadratic Function Results ---")
            print("X values:", x)
            print("Y values:", y)
            print("Discriminant:", function_02.discriminant())
            print("Roots:", function_02.roots())
            print("Concavity:", function_02.concavity())
            print("Vertex:", function_02.vertex())
            print("Y intercept:", function_02.y_intercept())

        case 3:
            # Getting exponential function base
            while True:
                try:
                    base = float(input("Enter coefficient: "))
                    if base <= 0:
                        print("The coefficient cannot be less than zero.")

                        continue
                    break
                except ValueError:

                    print("Please enter a valid number.")

            # Creating the exponential function
            function_03 = ExponentialFunction(base)

            while True:
                try:
                    quantity = int(input("How many x values do you want to enter?: "))
                    if quantity <= 0:
                        print("Please enter a number greater than zero.")
                        continue
                    break
                except ValueError:
                    print("Please enter a valid integer.")

            x_values = []

            for i in range(quantity):
                while True:
                    try:
                        x = float(input(f"Enter x value {i + 1}: "))
                        x_values.append(x)
                        break
                    except ValueError:
                        print("Please enter a valid number.")
            # Generating points
            x, y = function_03.generate_points(x_values)

            y_intercept = function_03.y_intercept()
            asymptote = function_03.horizontal_asymptote()

            plot_exponential(x, y, y_intercept, asymptote)

            print("\n--- Exponential Function Results ---")
            print("X values:", x)
            print("Y values:", y)
            print("Behavior:", function_03.behavior())
            print("Y intercept:", function_03.y_intercept())
            print("Horizontal asymptote:", function_03.horizontal_asymptote())

        case 4:
            #CASE LOG
            while True:
                try:
                    base = float(input("Enter coefficient: "))
                    if base <= 0 or base == 1:
                        print("The coefficient cannot be less than zero and equals one.")
                        continue
                    break
                except ValueError:

                    print("Please enter a valid number.")

            function_04 = LogarithmicFunction(base)

            while True:
                try:
                    quantity = int(input("How many x values do you want to enter?: "))
                    if quantity <= 0:
                        print("Please enter a number greater than zero.")
                        continue
                    break
                except ValueError:
                    print("Please enter a valid integer.")

            x_values = []

            for i in range(quantity):
                while True:
                    try:
                        x = float(input(f"Enter x value {i + 1}: "))
                        if x > 0:
                            x_values.append(x)
                            break
                    except ValueError:
                        print("Please enter a valid number.")

            # Generating points
            x, y = function_04.generate_points(x_values)

            print("\n--- Logarithmic Function Results ---")
            print("X values:", x)
            print("Y values:", y)
            print("Behavior:", function_04.behavior())
            print("X intercept:", function_04.x_intercept())
            print("Vertical asymptote:", function_04.vertical_asymptote())

            #GRAPHS

            plot_logarithmic(
                x,
                y,
                function_04.x_intercept(),
                base,
                function_04.vertical_asymptote()
            )

        #this is only for trigonometric functions

        case 5:
            print("\n=== TRIGONOMETRIC FUNCTIONS ===")
            print("1 - Sine")
            print("2 - Cosine")
            print("3 - Tangent")
            print("4 - Cosecant")
            print("5 - Secant")
            print("6 - Cotangent")
            print("0 - END")

            trig_option = int(input("\nChoose a function: "))

            match trig_option:
                case 1:
                    #SIN
                    while True:
                        try:
                            A = float(input("Enter A: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            B = float(input("Enter B: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            C = float(input("Enter C: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            D = float(input("Enter D: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    function_01 = SineFunction(A, B, C, D)

                    while True:
                        try:
                            quantity = int(input("How many X values? "))
                            if quantity <= 0:
                                print("Please enter a number greater than zero.")
                                continue
                            break
                        except ValueError:
                            print("Please enter a valid integer.")

                    x_values = []

                    for i in range(quantity):
                        while True:
                            try:
                                x = float(input(f"Enter X value {i + 1}: "))
                                x_values.append(x)
                                break
                            except ValueError:
                                print("Please enter a valid number.")

                    x, y = function_01.generate_points(x_values)

                    print("X values:", x)
                    print("Y values:", y)
                    print("Amplitude:", function_01.amplitude())
                    print("Period:", function_01.period())
                    print("Maximum:", function_01.maximum())
                    print("Minimum:", function_01.minimum())
                    print("Zeros:", function_01.zeros())

                    plot_sine(x, y, A, B, C, D)

                case 2:
                    #COS
                    while True:
                        try:
                            A = float(input("Enter A: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            B = float(input("Enter B: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            C = float(input("Enter C: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            D = float(input("Enter D: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    function_02 = CosineFunction(A, B, C, D)

                    while True:
                        try:
                            quantity = int(input("How many X values? "))
                            if quantity <= 0:
                                print("Please enter a number greater than zero.")
                                continue
                            break
                        except ValueError:
                            print("Please enter a valid integer.")

                    x_values = []

                    for i in range(quantity):
                        while True:
                            try:
                                x = float(input(f"Enter X value {i + 1}: "))
                                x_values.append(x)
                                break
                            except ValueError:
                                print("Please enter a valid number.")

                    x, y = function_02.generate_points(x_values)

                    print("X values:", x)
                    print("Y values:", y)
                    print("Amplitude:", function_02.amplitude())
                    print("Period:", function_02.period())
                    print("Maximum:", function_02.maximum())
                    print("Minimum:", function_02.minimum())
                    print("Zeros:", function_02.zeros())

                    plot_cos(x, y, A, B, C, D)

                case 3:
                    #TANGENT
                    while True:
                        try:
                            A = float(input("Enter A: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            B = float(input("Enter B: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            C = float(input("Enter C: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            D = float(input("Enter D: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    function_03 = TangentFunction(A, B, C, D)

                    while True:
                        try:
                            quantity = int(input("How many X values? "))
                            if quantity <= 0:
                                print("Please enter a number greater than zero.")
                                continue
                            break
                        except ValueError:
                            print("Please enter a valid integer.")

                    x_values = []

                    for i in range(quantity):
                        while True:
                            try:
                                x = float(input(f"Enter X value {i + 1}: "))
                                x_values.append(x)
                                break
                            except ValueError:
                                print("Please enter a valid number.")

                    x, y = function_03.generate_points(x_values)

                    print("X values:", x)
                    print("Y values:", y)
                    print("Period:", function_03.period())
                    print("Zeros:", function_03.zeros())
                    print("Vertical asymptote:", function_03.vertical_asymptote())

                    plot_tangent(x, y, A, B, C, D)

                case 4:
                    #COSECANT
                    while True:
                        try:
                            A = float(input("Enter A: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            B = float(input("Enter B: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            C = float(input("Enter C: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            D = float(input("Enter D: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    function_04 = CosecantFunction(A, B, C, D)

                    while True:
                        try:
                            quantity = int(input("How many X values? "))
                            if quantity <= 0:
                                print("Please enter a number greater than zero.")
                                continue
                            break
                        except ValueError:
                            print("Please enter a valid integer.")

                    x_values = []

                    for i in range(quantity):
                        while True:
                            try:
                                x = float(input(f"Enter X value {i + 1}: "))
                                x_values.append(x)
                                break
                            except ValueError:
                                print("Please enter a valid number.")

                    x, y = function_04.generate_points(x_values)

                    print("X values:", x)
                    print("Y values:", y)
                    print("Period:", function_04.period())
                    print("Zeros:", function_04.zeros())
                    print("Vertical asymptote:", function_04.vertical_asymptote())
                
                    plot_cosecant(x, y, A, B, C, D)                
                
                case 5:
                    #SECANT
                    while True:
                        try:
                            A = float(input("Enter A: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            B = float(input("Enter B: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            C = float(input("Enter C: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            D = float(input("Enter D: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    function_05 = SecantFunction(A, B, C, D)

                    while True:
                        try:
                            quantity = int(input("How many X values? "))
                            if quantity <= 0:
                                print("Please enter a number greater than zero.")
                                continue
                            break
                        except ValueError:
                            print("Please enter a valid integer.")

                    x_values = []

                    for i in range(quantity):
                        while True:
                            try:
                                x = float(input(f"Enter X value {i + 1}: "))
                                x_values.append(x)
                                break
                            except ValueError:
                                print("Please enter a valid number.")

                    x, y = function_05.generate_points(x_values)

                    print("X values:", x)
                    print("Y values:", y)
                    print("Period:", function_05.period())
                    print("Zeros:", function_05.zeros())
                    print("Vertical asymptote:", function_05.vertical_asymptote())

                    plot_secant(x, y, A, B, C, D)

                case 6:
                    #COTANGENT
                    while True:
                        try:
                            A = float(input("Enter A: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            B = float(input("Enter B: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            C = float(input("Enter C: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    while True:
                        try:
                            D = float(input("Enter D: "))
                            break
                        except ValueError:
                            print("Please enter a valid number.")

                    try:
                        D = float(input("Enter D: "))
                    except ValueError:
                        print("Please enter a valid number.")

                    function_06 = CotangentFunction(A, B, C, D)

                    while True:
                        try:
                            quantity = int(input("How many X values? "))
                            if quantity <= 0:
                                print("Please enter a number greater than zero.")
                                continue
                            break
                        except ValueError:
                            print("Please enter a valid integer.")

                    x_values = []

                    for i in range(quantity):
                        while True:
                            try:
                                x = float(input(f"Enter X value {i + 1}: "))
                                x_values.append(x)
                                break
                            except ValueError:
                                print("Please enter a valid number.")

                    x, y = function_06.generate_points(x_values)

                    print("X values:", x)
                    print("Y values:", y)
                    print("Period:", function_06.period())
                    print("Zeros:", function_06.zeros())
                    print("Vertical asymptote:", function_06.vertical_asymptote())

                    plot_cotangent(x, y, A, B, C, D)

                case 0:
                    pass

                case _:
                    pass

        case 0:
            pass

        case _:
            pass


if __name__ == "__main__":
    main()