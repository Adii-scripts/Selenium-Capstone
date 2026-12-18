"""
testdata/create_testdata.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Run this script once to generate TestData.xlsx with the required headers
and a placeholder data row.

Usage (from the project root):
    python testdata/create_testdata.py

After running, open testdata/TestData.xlsx and replace the two
"REPLACE_ME" placeholders in row 2 with your real Guru99 credentials.
"""

from pathlib import Path
import openpyxl

OUTPUT_FILE = Path(__file__).parent / "TestData.xlsx"


def create_testdata() -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Credentials"

    # Header row
    ws.append(["User ID", "Password"])

    # Placeholder data row – replace with real credentials
    ws.append(["REPLACE_ME", "REPLACE_ME"])

    # Basic column widths for readability
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 20

    wb.save(OUTPUT_FILE)
    print(f"Created: {OUTPUT_FILE}")
    print(
        "\nNext step:\n"
        "  1. Visit https://demo.guru99.com/V4/\n"
        "  2. Under 'Steps To Generate Access', click the 'here' link.\n"
        "  3. Enter your email and submit – credentials will be shown on screen.\n"
        "  4. Open testdata/TestData.xlsx and replace the REPLACE_ME values in row 2\n"
        "     with the generated User ID and Password.\n"
        "  5. Save the file and run: pytest -v\n"
    )


if __name__ == "__main__":
    create_testdata()
