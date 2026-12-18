"""
utilities/excel_utils.py
~~~~~~~~~~~~~~~~~~~~~~~~
Utility for reading test data from an Excel workbook (.xlsx).
"""

import logging
from pathlib import Path
from typing import Tuple

import openpyxl

logger = logging.getLogger(__name__)

# Sentinel value used in the placeholder row; tests detect it and skip/fail early.
PLACEHOLDER = "REPLACE_ME"


class ExcelUtils:
    """Static helpers for reading test data from Excel files."""

    @staticmethod
    def read_credentials(file_path: str | Path) -> Tuple[str, str]:
        """
        Read the first data row from *file_path* and return ``(user_id, password)``.

        The workbook must have a header row with columns "User ID" and "Password"
        and exactly one data row beneath it.

        Parameters
        ----------
        file_path : str | Path
            Absolute or relative path to TestData.xlsx.

        Returns
        -------
        (user_id, password) : Tuple[str, str]

        Raises
        ------
        FileNotFoundError
            If the Excel file does not exist.
        ValueError
            If headers are wrong, the data row is missing, or placeholder values
            have not been replaced yet.
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(
                f"[ExcelUtils] Test data file not found: {path}\n"
                "Run 'python testdata/create_testdata.py' to generate it, "
                "then replace the REPLACE_ME placeholders with real credentials."
            )

        logger.info("Reading credentials from %s", path)
        wb = openpyxl.load_workbook(path, data_only=True)
        ws = wb.active

        # Validate headers (row 1)
        headers = [str(cell.value).strip() if cell.value else "" for cell in ws[1]]
        if "User ID" not in headers or "Password" not in headers:
            raise ValueError(
                f"[ExcelUtils] Expected headers 'User ID' and 'Password' in row 1 "
                f"of {path}. Found: {headers}"
            )

        uid_col = headers.index("User ID") + 1   # openpyxl is 1-indexed
        pwd_col = headers.index("Password") + 1

        # Read data row (row 2)
        if ws.max_row < 2:
            raise ValueError(
                f"[ExcelUtils] No data row found in {path}. "
                "Update testdata/TestData.xlsx with generated credentials."
            )

        user_id = str(ws.cell(row=2, column=uid_col).value or "").strip()
        password = str(ws.cell(row=2, column=pwd_col).value or "").strip()

        # Detect unfilled placeholders
        if user_id == PLACEHOLDER or password == PLACEHOLDER:
            raise ValueError(
                "Update testdata/TestData.xlsx with generated credentials – "
                "the file still contains placeholder values (REPLACE_ME). "
                "Visit https://demo.guru99.com/V4/, follow 'Steps To Generate Access', "
                "and paste the real User ID and Password into row 2 of TestData.xlsx."
            )

        if not user_id or not password:
            raise ValueError(
                f"[ExcelUtils] User ID or Password is empty in {path}. "
                "Update testdata/TestData.xlsx with generated credentials."
            )

        logger.info("Credentials read successfully (User ID: %s)", user_id)
        return user_id, password
