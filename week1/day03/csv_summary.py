import csv

col_names = ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]
numeric_cols = ["sepal_length", "sepal_width", "petal_length", "petal_width"]

with open('iris_data.csv', newline='') as csvfile:
    csv_dic = list(csv.DictReader(csvfile, fieldnames=col_names))

    def summarize(rows, col):
        group_by_col = [float(row[col]) for row in rows]
        return {
            'max': max(group_by_col),
            'min': min(group_by_col),
            'mean': round(sum(group_by_col)/len(group_by_col), 2)
        }
    
    for ncol in numeric_cols:
        summary = summarize(csv_dic,ncol)

        print(f"{ncol:12s} = max:{summary['max']} min:{summary['min']} mean:{summary['mean']}")


  