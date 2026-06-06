# AccuKnox Django Trainee Assignment

This project contains solutions for the Django Signals and Python Class questions provided in the assignment.

---

## Question 1

### Are Django signals synchronous or asynchronous by default?

### Approach

To verify this, I created a `post_save` signal and added a delay of 5 seconds using `time.sleep(5)` inside the signal handler.

### Observation

When a new object was created, the signal executed first and the object creation call returned only after the 5-second delay was completed. The total execution time was approximately 5 seconds.

### Conclusion

Based on the observed behavior, Django signals are synchronous by default. The caller waits until the signal handler finishes execution.

---

## Question 2

### Do Django signals run in the same thread as the caller?

### Approach

I printed the thread ID from both the calling code and the signal handler using Python's `threading.get_ident()` function.

### Observation

The thread ID printed by the caller and the thread ID printed inside the signal handler were exactly the same.

Example:

Main Thread ID: 23496

Signal Thread ID: 23496

### Conclusion

Since both thread IDs matched, it confirms that Django signals run in the same thread as the caller by default.

---

## Question 3

### Do Django signals run in the same database transaction as the caller?

### Approach

I used `transaction.atomic()` and created an object inside the transaction block. Inside the signal handler, I checked whether the newly created object was already accessible from the database.

### Observation

The signal handler was able to find the object successfully before the transaction block completed.

Output:

Object visible inside signal: True

### Conclusion

This shows that the signal was executed within the same transaction context as the caller.

---

## Rectangle Class

### Requirement

Create a Rectangle class that accepts `length` and `width` during initialization and supports iteration.

### Implementation

The `__iter__()` method was implemented to return the length first and then the width in the required dictionary format.

### Output

{'length': 10}

{'width': 20}

### Conclusion

The Rectangle object can be iterated successfully and produces the expected output in the required order.