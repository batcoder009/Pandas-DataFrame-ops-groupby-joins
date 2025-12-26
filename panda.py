
import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Dept': ['HR', 'IT', 'IT', 'Finance'],
    'Salary': [50000, 60000, 55000, 70000]
}
df = pd.DataFrame(data)
print("DataFrame:\n", df)

high_salary = df[df['Salary'] > 55000]
print("\nSalary > 55000:\n", high_salary)

df['Bonus'] = df['Salary'] * 0.1
print("\nWith Bonus:\n", df)

avg_salary = df.groupby('Dept')['Salary'].mean()
print("\nAverage Salary per Dept:\n", avg_salary)

dept_info = pd.DataFrame({
    'Dept' : ['Hr','It','Finance'],
    'Location' : ['NY','LA','SF']
})