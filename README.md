# comparing-weight
A Python script that reads the weight of 5 people and, at the end, displays the highest and lowest weight recorded.

# ⚖️ Weight Comparator

This is a command-line Python program that determines the highest and lowest weight within a group of five people.

The script uses a `for` loop to ask for the weight of five users, one by one. During the iterations, it continuously stores and updates what the highest and lowest weights entered so far have been. At the end of the loop, the results are displayed.

## How to Use

1.  Make sure you have Python installed on your system.
2.  Save the code as a `.py` file (e.g., `comparing_weight.py`).
3.  Open your terminal or command prompt.
4.  Run the script with the following command:
    ```sh
    python comparing_weight.py
    ```
5.  The program will ask for the weight of 5 people. Enter a weight and press Enter after each prompt.
6.  After the fifth weight is entered, the highest and lowest weights from the group will be displayed.

## Program Logic

* **Variable Initialization:** Two variables, `greater_weight` and `lower_weight`, are created to store the highest and lowest weight values.
* **First Value Logic:** On the first iteration of the loop (`if users == 0`), the first weight entered is assigned to both `greater_weight` and `lower_weight`. This establishes a baseline for future comparisons.
* **Subsequent Comparisons:** From the second iteration onwards, each new `weight` entered is compared against the current values of `greater_weight` and `lower_weight`.
    * If the new weight is greater than `greater_weight`, it becomes the new `greater_weight`.
    * If the new weight is less than `lower_weight`, it becomes the new `lower_weight`.
* **Final Result:** After the `for` loop completes its 5 runs, the `greater_weight` and `lower_weight` variables will hold the maximum and minimum values from the entire group, which are then printed to the screen.
