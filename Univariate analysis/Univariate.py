class Univariate():
     def QuanQual(dataset):
        qual = []
        quan = []
        for columnName in dataset.columns:
            if dataset[columnName].dtype == "O":
                qual.append(columnName)
            else:
                quan.append(columnName)
        return qual,quan

    def Univariate(dataset,quan):
        descriptive=pd.DataFrame(index=["Mean","Median","Mode",
                                        "Q1:25%","Q2:50%","Q3:75%","Q4:99%","Q5:100%",
                                        "IQR","1.5Rule","Lesser","Greater","Min","Max","skewness","kurtosis"],columns=quan)
        for ColumnName in quan:
            descriptive[ColumnName]["Mean"]=dataset[ColumnName].mean()
            descriptive[ColumnName]["Median"]=dataset[ColumnName].median()
            descriptive[ColumnName]["Mode"]=dataset[ColumnName].mode()[0]
            descriptive[ColumnName]["Q1:25%"]=dataset.describe()[ColumnName]["25%"]
            descriptive[ColumnName]["Q2:50%"]=dataset.describe()[ColumnName]["50%"]
            descriptive[ColumnName]["Q3:75%"]=dataset.describe()[ColumnName]["75%"]
            descriptive[ColumnName]["Q4:99%"]=np.percentile(dataset[ColumnName],99)
            descriptive[ColumnName]["Q5:100%"]=dataset.describe()[ColumnName]["max"]
            descriptive[ColumnName]["IQR"]= descriptive[ColumnName]["Q3:75%"]-descriptive[ColumnName]["Q1:25%"]
            descriptive[ColumnName]["1.5Rule"]=1.5*descriptive[ColumnName]["IQR"]
            descriptive[ColumnName]["Lesser"]=descriptive[ColumnName]["Q1:25%"]-descriptive[ColumnName]["1.5Rule"]
            descriptive[ColumnName]["Greater"]=descriptive[ColumnName]["Q3:75%"]+descriptive[ColumnName]["1.5Rule"]
            descriptive[ColumnName]["Min"]=dataset[ColumnName].min()
            descriptive[ColumnName]["Max"]=dataset[ColumnName].max()
            descriptive[ColumnName]["skewness"]=dataset[ColumnName].skew()
            descriptive[ColumnName]["kurtosis"]=dataset[ColumnName].kurtosis()
        return descriptive