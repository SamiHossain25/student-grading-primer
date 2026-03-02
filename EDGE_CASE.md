# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
- Missing data
- Whitespace-only name or course
- Mark must be convertible
- Partial updates allowed (i.e. not all fields will be changed)
- There are no students or no marks in `/stats`
- Request body is not valid JSON

2) How you have accounted for this in your implementation
- If data is missing than an error is raised and if marks missing it is defaulted to 0
- If name or course is not a string or empty an error is raised. If there are any whitespaces, it is trimmed.
- Mark is always changed to int and if it it does not work then an error is raised
- If there are empty fields then it is defaulted to none so nothing gets changed
- If there are no marks (i.e. no students) then an error is raised
- I have added an error where if it there is nothing in data, or it is not a dict, then an error is raised