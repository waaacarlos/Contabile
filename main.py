import pandas as pd
from pathlib import Path

import BankParser


def get_parser(file: Path):
    name = file.name.lower()
    if "intesa" in name:
        return BankParser.IntesaParser(file)
    elif "bbva" in name:
        return BankParser.BBVAParser(file)
    elif "revolut" in name:
        return BankParser.RevolutParser(file)
    elif "satispay" in name:
        return BankParser.SatispayParser(file)
    else:
        return None


def main():
    folder = Path("estratti/")
    dfs = []

    for file in folder.iterdir():
        parser = get_parser(file)
        if not parser:
            print(f"Nessun parser per {file.name}")
            continue
        print(f"Elaboro {file.name}...")
        df = parser.parse()
        dfs.append(df)

    if dfs:
        all_data = pd.concat(dfs, ignore_index=True)
        all_data = all_data.sort_values(by='data', ascending=False)

        with pd.ExcelWriter(output_file, engine='xlsxwriter') as writer:
            all_data.to_excel(writer, index=False, sheet_name='Spese')
            workbook = writer.book
            worksheet = writer.sheets['Spese']

            currency_format = workbook.add_format(
                {'num_format': '#,##0.00 [$EUR];-#,##0.00 [$EUR]'}
            )
            worksheet.set_column('F:F', 15, currency_format)
            worksheet.autofilter(0, 0, len(all_data), len(all_data.columns) - 1)

        print("File unico generato: spese_unificate.xlsx")


output_file = "spese_unificate.xlsx"
if __name__ == "__main__":
    main()
