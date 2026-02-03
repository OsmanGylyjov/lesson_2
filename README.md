Errors:
📝 Developer’s Bug Report & Patch Notes
1. Feature Gap: Static Goals
•	Issue: Once a goal was saved, it was permanent. There was no way to rename or update a task without deleting it and starting over.
•	Solution: Added an Update (Edit) function. Users can now modify the text of any goal while keeping its completion status intact.
2. Logic Bug: Out-of-Bounds Input
•	Issue: The program would fail or remain silent if a user entered a number that wasn't on the list (e.g., typing "10" when there are only 3 goals).
•	Solution: Improved the validation logic. The program now cross-references the input with the list length and provides a helpful error message: "Goal #10 does not exist (Range: 1-3)."
3. Critical Bug: Incorrect Deletion Index
•	Issue: Typing 3d was not accurately targeting the 3rd goal; it often defaulted to deleting the last item due to how the string was sliced.
•	Solution: Fixed the string parsing. The code now specifically isolates the integer before the "d" and maps it correctly to the list index.
________________________________________

