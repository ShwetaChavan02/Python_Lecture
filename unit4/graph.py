# graph database
# graph database
df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product wise Revenue"
)

# line chart
# tempearture variation
sensor_data['Temperature'].plot(
    kind = 'line',
    title = 'Temperature sensus'
)

# histogram
# #Histogram - Distribution of temperature
sensor_data['Temperature'].plot(
    kind = 'hist',
    title = 'Temperature distribution',
    bins=5
)