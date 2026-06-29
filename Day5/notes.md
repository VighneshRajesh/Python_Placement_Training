# Arguments in Python
- An argument (also called a parameter) is a value passed to a function.
- A function uses that value to do something.

## Pseudo Code: Function with Argument
BEGIN
    RECEIVE name
    PRINT "Hello " + name
END

## Types of Arguments
1. Positional Arguments
   - Values are passed in order.
   - Example: `greet("Alice", 25)`
   - Pseudo Code:
     BEGIN
         RECEIVE firstName, age
         PRINT firstName, age
     END
2. Default Arguments
   - A value is used if no value is given.
   - Example: `def greet(name="User"):`
   - Pseudo Code:
     BEGIN
         IF name is not given
             name = "User"
         ENDIF
         PRINT "Hello " + name
     END
3. Arbitrary Arguments
   - Used when you do not know how many values will be passed.
   - `*args` collects extra values as a tuple.
   - Pseudo Code:
     BEGIN
         RECEIVE many values
         STORE them in a list
         PRINT all values
     END
4. Keyword Arguments
   - Values are passed by name.
   - Example: `greet(name="Alice")`
   - Pseudo Code:
     BEGIN
         RECEIVE name = "Alice"
         PRINT "Hello " + name
     END
5. Mixed Arguments
   - A combination of positional and keyword arguments.
   - Pseudo Code:
     BEGIN
         RECEIVE name, age, city
         PRINT name, age, city
     END

## Argument Packing
- When many values are passed, they can be packed together.
- `*args` packs values into a tuple.
- `**kwargs` packs values into a dictionary.
- Pseudo Code:
  BEGIN
      CREATE empty list
      ADD all values to list
      SEND the list to the function
  END

## Unpacking Arguments
- This means taking values from a tuple or dictionary and sending them to a function.
- Example: `person = ("Alice", 20)` and then `greet(*person)`.
- Pseudo Code:
  BEGIN
      CREATE a list of values
      SEND each value one by one to the function
  END

# Lambda Function in Python
- A lambda function is a small anonymous function.
- It is used for simple tasks.
- It is written in one line.
- Example: `add = lambda a, b: a + b`
- Pseudo Code:
  BEGIN
      CREATE a function that adds two numbers
      RETURN the result
  END


# OOPS
### Class & Objects


## Constructors:
- Is special Method that is automatically called when object is created.
- Constructor Initializes Objects
- Constructors refers to the class

# Types of Constructor
1. Default (Non Parameterized)
2. Parameters