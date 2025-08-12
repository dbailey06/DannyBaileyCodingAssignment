from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error, r2_score


#Lineral regression model using selected store and units sold.
def displayPlot(data, storeVal):
    supermarketData = data.groupby(['week']).agg(totalUnits=('units', 'sum')).reset_index()
    
    # Define independent (X) and dependent (y) variables
    X = supermarketData[['week']]  
    y = supermarketData['totalUnits']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, random_state=42)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    
    plt.scatter(X_test, y_test, color='blue', label='Actual Data')
    plt.plot(X_test, y_pred, color='red', linewidth=2, label='Regression Line')
    plt.xlabel('week')
    plt.ylabel('totalUnits')
    plt.title('Linear Regression with Predictions')
    plt.legend()
    plt.show()
    
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f'Mean Squared Error: {mse}')
    print(f'R-squared: {r2}')