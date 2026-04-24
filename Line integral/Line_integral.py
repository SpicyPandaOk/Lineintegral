import math as m


def force_field(x,y,z ):

    return [x**2, y**2, z**2]



def x_func(t):

    return 2* t

    

def y_func(t):

    return 3 * t
def z_func(t):
    return m.sin(t)

    

def get_derivative(func, t, h=0.0001):

    return (func(t + h) - func(t)) / h

class Curve:

    def __init__(self, t):

        self.t = t

        self.x = x_func(t)
        self.y = y_func(t)
        self.z = z_func(t)

        self.xdt = get_derivative(x_func, t)

        self.ydt = get_derivative(y_func, t)

        self.zdt  = get_derivative(z_func, t)


def work(t_naught, t_fin, n):

    total = 0

    change_amount = (1 / n) * (t_fin - t_naught)

    for k in range (n):

        my_curve = Curve(k * change_amount + t_naught)

        force_vector = force_field(x_func(k*change_amount + t_naught), y_func(k*change_amount + t_naught), z_func(k*change_amount + t_naught))

        x_amount = my_curve.xdt * force_vector[0]

        y_amount = my_curve.ydt * force_vector[1]
        
        z_amount = my_curve.zdt * force_vector[2]

        total += (x_amount + y_amount + z_amount) * change_amount

    return total

        

print(work(0,1,1000))