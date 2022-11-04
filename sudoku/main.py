"""Imports"""
import math


def main():

    # Gloval Vars
    BOXES = {}
    ROWS = {}
    COLUMNS = {}
    EMPTY_FIELDS = []

    # Global Functions
    def set_field_val(field: dict, val: int):
        """Sets the `field`'s value, clears its `possible_vals`, and removes it from the `EMPTY_FIELDS` list.

        Args:
            field (dict): The target field
            val (int): The value to set
        """
        field["val"] = val
        field["possible_vals"] = []
        EMPTY_FIELDS.remove(field)

    # TODO: Test if the below function is working first
    def set_field_val_and_refresh_sections(field: dict, val: int):
        """Runs the `set_field_val` function, and refreshes the seen sections' `possible_vals`

        Args:
            field (dict): The target field
            val (int): The value to set
        """
        set_field_val(field, val)
        for field in ROWS[field["row"]]:
            if val in field["possible_vals"]:
                field["possible_vals"].remove(val)
        for field in COLUMNS[field["column"]]:
            if val in field["possible_vals"]:
                field["possible_vals"].remove(val)
        for field in BOXES[field["box"]]:
            if val in field["possible_vals"]:
                field["possible_vals"].remove(val)

    # Initializing Boxes, Rows, And Columns
    for i in range(1, 10):
        BOXES[str(i)] = []
        ROWS[str(i)] = []
        COLUMNS[str(i)] = []

    # Creating Empty Fields' Dictionaries, And Filling Boxes, Rows, And Columns
    for i in range(1, 10):  # Loop over boxes
        # COLUMN_RANGE: Keeps returning 0,1,2 consecutively
        COLUMN_RANGE = abs((i % 3) - 1) + (not i % 3 and 1)
        # ROW_RANGE: Returns 3 zeros, then 3 ones, then 3 twos
        ROW_RANGE = math.ceil(i / 3) - 1
        BOX = BOXES[str(i)]
        for j in range(1 + ROW_RANGE * 3, 4 + ROW_RANGE * 3):  # Loop over rows
            ROW = ROWS[str(j)]
            for k in range(
                1 + COLUMN_RANGE * 3, 4 + COLUMN_RANGE * 3
            ):  # Loop over columns
                FIELD = {
                    "val": None,
                    "possible_vals": list(range(1, 10)),
                    "box": i,
                    "row": j,
                    "column": k,
                }
                EMPTY_FIELDS.append(FIELD)
                BOX.append(FIELD)
                ROW.append(FIELD)
                COLUMNS[str(k)].append(FIELD)

    # Setting Starting Field Numbers:
    vals = {
        # (index:val)
        "3": 4,
        "4": 6,
        "8": 1,
        "10": 9,
        "13": 2,
        "20": 4,
        "22": 8,
        "23": 1,
        "24": 5,
        "26": 7,
        "30": 2,
        "33": 8,
        "37": 4,
        "38": 1,
        "43": 7,
        "45": 7,
        "49": 3,
        "50": 8,
        "54": 7,
        "61": 5,
        "62": 4,
        "68": 4,
        "71": 8,
        "75": 6,
        "77": 9,
    }

    for i, (index, val) in enumerate(vals.items()):
        index = int(index)
        set_field_val(EMPTY_FIELDS[index - i], val)

    # Initial Pencil Marking (ie marking the possible vals)
    def clear_fields_by_section(sections: dict):
        """
        Clear the `possible_vals` by the numbers present in their corresponding sections, ie their rows, columns, and boxes.

        Args:
            sections (dict): An array of all the rows, columns, or boxes.
        """
        for _, section in sections.items():
            for val in [field["val"] for field in section if field["val"]]:
                for field in section:
                    possible_vals = field["possible_vals"]
                    if not field["val"] and val in possible_vals:
                        possible_vals.remove(val)

    clear_fields_by_section(ROWS)
    clear_fields_by_section(COLUMNS)
    clear_fields_by_section(BOXES)

    # Solving Strategies:

    # ... 1 - NAKED SINGLE ...
    # A cell with only one candidate is called a Naked Single.
    # The sole candidate is the solution to the cell.
    # All other appearances of the the same candidate, if any, are eliminated if
    #   they can be seen by the single.
    def naked_single_full_loop():
        """Loop over all Sudoku fields to find naked singles"""
        for field in EMPTY_FIELDS:
            possible_vals = field["possible_vals"]
            if len(possible_vals) == 1:
                print(
                    f'The field in row {field["row"]}, column {field["column"]}, box {field["box"]}, is a naked single field.'
                )
                input("Press enter to set value")
                set_field_val_and_refresh_sections(field, possible_vals[0])

    def naked_single_refresh_sections_only_loop(field):
        """Loops over the sections seen by the field to check if any naked singles have emerged, and sets their values

        Args:
            field (_type_): _description_
        """
        pass

    # Main loop to solve Suduko

    for test in EMPTY_FIELDS:
        print(test["possible_vals"])


if __name__ == "__main__":
    main()
