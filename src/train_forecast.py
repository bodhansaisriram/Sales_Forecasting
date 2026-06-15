import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from data_preprocessing import load_data, create_features

df = load_data('../data/sample_sales.csv')
df = create_features(df)

X = df[['Year','Month','Day','DayOfWeek']]
y = df['Sales']

split = int(len(df)*0.8)
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]

model = LinearRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)

mae = mean_absolute_error(y_test, pred)
print('MAE:', mae)

future = X.tail(30)
forecast = model.predict(future)
print('Forecast Generated')
