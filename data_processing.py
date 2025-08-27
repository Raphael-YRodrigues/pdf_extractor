from pathlib import Path
import pandas as pd

def load_tables(
        reference_month,
        data_folder,
        excel_file
):
    data_path = Path(data_folder) / excel_file
    raw_data = pd.read_excel(data_path)
    filtered_data = filter_data_per_month(
        raw_data = raw_data,
        reference_month = reference_month,
    )
    table_sales = generate_number_of_sales(data=filtered_data)    
    table_volume = generate_volume_of_sales(data=filtered_data)
    table_ticket_mean = generate_ticket_mean(data=filtered_data)
    return {
        'table_sales': table_sales,
        'table_volume': table_volume,
        'table_ticket_mean': table_ticket_mean
    }

def filter_data_per_month(
        raw_data, 
        reference_month, 
        collumn_date_time='Data/Hora',
    ):
    filter = raw_data[collumn_date_time].apply(
        lambda dt: dt.strftime('%Y-%m') == reference_month
    )
    filtered_data = raw_data.loc[filter]
    if filtered_data.empty:
        raise Exception(f'There is no data for the month {reference_month}')
    return filtered_data

def generate_number_of_sales(data,
                             collumn_seller='Vendedor',
                             collumn_product='Produto',
                             collumn_quantity='Quantidade',
                             ):
    return data.pivot_table(
        index=collumn_seller,
        columns=collumn_product,
        values=collumn_quantity,
        aggfunc='sum',
        margins=True,
        margins_name='Total'
    ).sort_values(by = 'Total')

def generate_volume_of_sales(data,
                             collumn_seller='Vendedor',
                             collumn_product='Produto',
                             collumn_volume='Valor Venda',
                             ):
    return data.pivot_table(
        index=collumn_seller,
        columns=collumn_product,
        values=collumn_volume,
        aggfunc='sum',
        margins=True,
        margins_name='Total'
    ).sort_values(by = 'Total')

def generate_ticket_mean(
        data,
        collumn_seller = 'Vendedor',
        collumn_volume = 'Valor Venda',
):
    return data.groupby(collumn_seller)[collumn_volume].mean()