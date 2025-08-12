import matplotlib.pyplot as plt

#using selected item and week show unit sales across supermarkets.
def displayPlot(data, weekVal, itemVal):
    #groups data based on supermarket.
    supermarketData = data.groupby(['supermarket']).agg(totalUnits=('units', 'sum'))
    supermarketData.reset_index(inplace=True)

    supermarketData.plot(x='supermarket', y='totalUnits', kind='bar', title=f'supermarket item {itemVal} sales by week {weekVal}')
    plt.xlabel('supermarket')
    plt.ylabel('totalUnits')
    plt.show()